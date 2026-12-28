"""Execute one documented Nexscope research operation and retain its response."""

import argparse
import json
import math
import os
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from uuid import uuid4


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _matches(value, schema, path):
    try:
        validate(value, schema, path)
    except ValueError:
        return False
    return True


def validate(value, schema, path='request'):
    kind = 'null' if value is None else type(value).__name__
    kind = {'dict': 'object', 'list': 'array', 'str': 'string', 'bool': 'boolean',
            'int': 'integer', 'float': 'integer' if isinstance(value, float) and value.is_integer() else 'number'}.get(kind, kind)
    allowed = schema.get('type')
    if isinstance(allowed, str):
        allowed = [allowed]
    if allowed and kind not in allowed and not (kind == 'integer' and 'number' in allowed):
        raise ValueError(f'{path} must be {" or ".join(allowed)}.')
    if 'enum' in schema and value not in schema['enum']:
        raise ValueError(f'{path} must be one of the documented values.')
    for keyword in ('anyOf', 'oneOf'):
        if keyword in schema:
            matches = sum(_matches(value, rule, path) for rule in schema[keyword])
            if matches == 0 or (keyword == 'oneOf' and matches != 1):
                raise ValueError(f'{path} must satisfy the documented input alternatives.')
    if kind == 'object':
        properties = schema.get('properties', {})
        missing = set(schema.get('required', ())) - value.keys()
        if missing:
            raise ValueError(f'{path} requires {", ".join(sorted(missing))}.')
        if schema.get('additionalProperties') is False and value.keys() - properties.keys():
            raise ValueError(f'{path} contains unsupported fields.')
        for key in value.keys() & properties.keys():
            validate(value[key], properties[key], f'{path}.{key}')
    elif kind == 'string':
        if not schema.get('minLength', 0) <= len(value) <= schema.get('maxLength', math.inf):
            raise ValueError(f'{path} is outside the documented length range.')
        if 'pattern' in schema and not re.search(schema['pattern'], value):
            raise ValueError(f'{path} does not match the documented format.')
    elif kind == 'array':
        if not schema.get('minItems', 0) <= len(value) <= schema.get('maxItems', math.inf):
            raise ValueError(f'{path} is outside the documented item count.')
        for item in value:
            validate(item, schema.get('items', {}), f'{path}[]')
    elif kind in {'integer', 'number'}:
        if not schema.get('minimum', -math.inf) <= value <= schema.get('maximum', math.inf):
            raise ValueError(f'{path} is outside the documented numeric range.')


def _reject_constant(_value):
    raise ValueError('JSON must use finite numbers.')


def _origin():
    origin = os.environ.get('NEXSCOPE_PROXY_BASE', 'https://api.nexscope.ai').rstrip('/')
    parsed = urlsplit(origin)
    host = parsed.hostname
    local_http = parsed.scheme == 'http' and host in {'localhost', '127.0.0.1', '::1'}
    if (not host or (parsed.scheme != 'https' and not local_http)
            or parsed.username or parsed.password or parsed.path or parsed.query or parsed.fragment):
        raise ValueError('NEXSCOPE_PROXY_BASE must be an HTTPS origin or a loopback test origin.')
    return origin


def _redact(value, key):
    fields = {'authorization', 'apikey', 'accesstoken', 'refreshtoken', 'password', 'cookie', 'setcookie', 'clientsecret'}
    if isinstance(value, dict):
        return {name: _redact(item, key) for name, item in value.items()
                if re.sub(r'[^a-z]', '', name.lower()) not in fields}
    if isinstance(value, list):
        return [_redact(item, key) for item in value]
    if isinstance(value, str) and key in value:
        return value.replace(key, '[REDACTED]')
    return value


def _send(endpoint, payload, key):
    request = Request(_origin() + endpoint, method='POST',
                      data=json.dumps(payload, ensure_ascii=False, allow_nan=False).encode(),
                      headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json',
                               'Accept': 'application/json', 'User-Agent': 'Nexscope-Research-Skill/1.0'})
    try:
        with build_opener(NoRedirect).open(request, timeout=180) as response:
            try:
                result = json.loads(response.read(), parse_constant=_reject_constant)
            except (UnicodeError, ValueError) as error:
                raise ValueError('Malformed response. Inspect the request outcome before trying again.') from error
            headers = {name: response.headers[name] for name in ('X-Cost-Credit', 'X-Cost-Token', 'X-Trace-Id')
                       if response.headers.get(name) is not None}
    except HTTPError as error:
        help_text = {401: 'Verify Nexscope authentication.', 402: 'Check available Nexscope credits.',
                     429: 'Honor Retry-After before considering a new request.'}.get(error.code, 'Inspect the request outcome.')
        retry_after = error.headers.get('Retry-After', '') if error.code == 429 else ''
        timing = f' Retry-After: {retry_after}s.' if retry_after.isdecimal() else ''
        raise ValueError(f'HTTP {error.code}. {help_text}{timing} No automatic retry.') from None
    except (URLError, TimeoutError) as error:
        raise ValueError('The response could not be retrieved. Inspect the request outcome before trying again.') from error
    return result, headers


def run(catalog_path, out_dir, normalize, check_result):
    catalog = json.loads(catalog_path.read_text(encoding='utf-8'))
    operations = {item['id']: item for item in catalog['operations'] if 'requestSchema' in item}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=operations)
    parser.add_argument('--params-file', type=Path, help='UTF-8 JSON request file.')
    parser.add_argument('--out', type=Path, default=Path('nexscope') / out_dir)
    parser.add_argument('--execute', action='store_true', help='Send one approved request. Invoking the API consumes credits.')
    args = parser.parse_args()
    try:
        operation = operations[args.operation]
        payload = json.loads(args.params_file.read_text(encoding='utf-8-sig'), parse_constant=_reject_constant) if args.params_file else {}
        validate(payload, operation['requestSchema'])
        payload = normalize(args.operation, payload)
        endpoint = operation['gatewayPath']
        if not args.execute:
            print(json.dumps({'mode': 'plan', 'operation': args.operation, 'endpoint': endpoint, 'fields': sorted(payload)}))
            return
        key = os.environ.get('NEXSCOPE_API_KEY', '')
        if not key or any(not 33 <= ord(char) <= 126 for char in key):
            raise ValueError('Set NEXSCOPE_API_KEY to a valid environment credential.')
        # Verify the artifact directory before sending a request.
        args.out.mkdir(parents=True, exist_ok=True)
        artifact = args.out / ('result-' + uuid4().hex + '.json')
        with artifact.open('x', encoding='utf-8') as stream:
            try:
                result, headers = _send(endpoint, payload, key)
                json.dump(_redact({'response': result, 'billingHeaders': headers}, key), stream, ensure_ascii=False, indent=2)
            except (OSError, ValueError) as error:
                stream.seek(0)
                stream.truncate()
                json.dump({'error': str(error)}, stream)
                raise ValueError(f'{error} See {artifact}.') from error
        if not isinstance(result, dict) or type(result.get('code')) is not int or result['code'] != 0:
            raise ValueError(f'Nexscope did not return a successful platform response. Inspect {artifact}.')
        try:
            data_available = check_result(args.operation, result.get('data'))
        except ValueError as error:
            raise ValueError(f'{error} See {artifact}.') from error
        print(json.dumps({'operation': args.operation, 'file': str(artifact.resolve()), 'dataAvailable': data_available}))
    except (OSError, ValueError) as error:
        print(f'Error: {error}', file=sys.stderr)
        raise SystemExit(1) from None
