#!/usr/bin/env python3
from pathlib import Path

from _research_client import run

CATALOG = Path(__file__).resolve().parent.parent / 'references' / 'api.json'


import math


def normalize(operation, payload):
    if operation == 'trustpilot-business-reviews':
        topics = payload.get('options', {}).get('topics')
        if isinstance(topics, str) and len([topic for topic in topics.split(',') if topic.strip()]) > 10:
            raise ValueError('Use at most ten Trustpilot topic IDs.')
    return payload


def check_result(operation, body):
    if (not isinstance(body, dict) or 'data' not in body or body.get('error') is not None
            or body.get('ok') is False or body.get('success') is False):
        raise ValueError('Public social response is unsuccessful or malformed.')
    cost = body.get('pointCost')
    if type(cost) not in (int, float) or not math.isfinite(cost) or cost < 0:
        raise ValueError('Public social response has no valid provider metering receipt.')
    if body['data'] is None:
        return False
    if not isinstance(body['data'], dict):
        raise ValueError('Public social response data must be an object or null.')
    return True


if __name__ == '__main__':
    run(CATALOG, 'public-social-research', normalize, check_result)
