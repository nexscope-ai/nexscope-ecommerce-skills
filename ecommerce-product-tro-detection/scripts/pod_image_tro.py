#!/usr/bin/env python3
from pathlib import Path

from _research_client import run

CATALOG = Path(__file__).resolve().parent.parent / 'references' / 'api.json'


import base64
import binascii
from urllib.parse import urlsplit


MAX_BYTES = 10 * 1024 * 1024
DATA_TYPES = {'data:image/jpeg;base64', 'data:image/png;base64', 'data:image/webp;base64', 'data:image/gif;base64'}


def normalize(operation, payload):
    image = payload['mainProductImage']
    if image.lower().startswith(('https:', 'http:')):
        url = urlsplit(image)
        if not url.hostname or url.username or url.password or any(char.isspace() for char in image):
            raise ValueError('Use a valid public HTTP(S) image URL without credentials.')
        return payload
    if image.startswith('data:'):
        media, separator, image = image.partition(',')
        if not separator or media not in DATA_TYPES:
            raise ValueError('Use a JPEG, PNG, WEBP, or GIF Base64 data URI.')
    if len(image) > 4 * ((MAX_BYTES + 2) // 3) or len(image) % 4:
        raise ValueError('Use valid Base64 for an image of at most 10 MiB.')
    try:
        decoded = base64.b64decode(image, validate=True)
    except (ValueError, binascii.Error) as error:
        raise ValueError('Use a public image URL or valid Base64.') from error
    supported = (decoded.startswith((b'\xff\xd8\xff', b'\x89PNG\r\n\x1a\n', b'GIF87a', b'GIF89a'))
                 or (decoded.startswith(b'RIFF') and decoded[8:12] == b'WEBP'))
    if not supported or len(decoded) > MAX_BYTES:
        raise ValueError('Use a JPEG, PNG, WEBP, or GIF image of at most 10 MiB.')
    return payload


def check_result(operation, body):
    if (not isinstance(body, dict) or body.get('status') != 'completed' or body.get('resultStatus') != 'success'
            or body.get('checkMode') != 'lite' or not isinstance(body.get('results'), list)):
        raise ValueError('POD image detection did not return a completed Lite result.')
    return bool(body['results'])


if __name__ == '__main__':
    run(CATALOG, 'pod-image-tro-detection', normalize, check_result)
