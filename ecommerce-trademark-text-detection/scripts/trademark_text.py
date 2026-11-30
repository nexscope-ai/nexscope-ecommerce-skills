#!/usr/bin/env python3
from pathlib import Path

from _research_client import run

CATALOG = Path(__file__).resolve().parent.parent / 'references' / 'api.json'


def normalize(operation, payload):
    if operation == 'field-reference':
        return payload
    normalized = dict(payload)
    for name in ('productTitle', 'productText'):
        if name in payload and payload[name] != payload[name].strip('\ufeff').strip():
            raise ValueError(f'{name} cannot have surrounding whitespace.')
    if 'regions' in payload:
        regions = list(dict.fromkeys('EM' if code.upper() == 'EU' else code.upper() for code in payload['regions']))
        if len(regions) > 20:
            raise ValueError('Use at most 20 distinct regions after normalization.')
        if regions:
            normalized['regions'] = regions
        else:
            normalized.pop('regions')
    if normalized.get('mode') == 'fast':
        normalized['riskMode'] = 'full'
    return normalized


def check_result(operation, gateway):
    upstream = gateway.get('data') if isinstance(gateway, dict) else None
    if (not isinstance(upstream, dict) or upstream.get('code') != 'OK'
            or not isinstance(upstream.get('data'), dict)
            or any(value.get('error') is not None or value.get('success') is False or value.get('ok') is False
                   for value in (gateway, upstream))):
        raise ValueError('Trademark source response is unsuccessful or malformed.')
    return True


if __name__ == '__main__':
    run(CATALOG, 'trademark-text-detection', normalize, check_result)
