#!/usr/bin/env python3
"""Search design-registration candidates through Nexscope; never issue a legal verdict."""

import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

PATH = "/api/v1/tools/research/ecDw/designSimilarSearch"
GATEWAY_STATUS_HEADER = "X-Nexscope-Sif-Gateway-Status"
FIELDS = {"imageUrl", "imageBase64", "title", "topK", "regions", "jurisdictionCodes", "topLoc", "locarnoClasses", "patentStatus", "semanticRerank"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def validate(params):
    if not isinstance(params, dict) or set(params) - FIELDS:
        raise ValueError("Use a JSON object with only the documented search fields.")
    if ("imageUrl" in params) == ("imageBase64" in params):
        raise ValueError("Provide exactly one of imageUrl or imageBase64.")
    for field, minimum, maximum in (("imageUrl", 8, 4096), ("imageBase64", 16, 20971520), ("title", 1, 4096)):
        if field not in params:
            continue
        value = params[field]
        if not isinstance(value, str) or not minimum <= len(value) <= maximum or value != value.strip() or any(ord(c) < 32 or 127 <= ord(c) <= 159 for c in value):
            raise ValueError(f"{field} must be a trimmed string of {minimum}–{maximum} characters.")
    if "imageUrl" in params:
        url = urllib.parse.urlsplit(params["imageUrl"])
        if url.scheme not in {"http", "https"} or not url.hostname or url.username or url.password:
            raise ValueError("imageUrl must be an HTTP(S) URL without embedded credentials.")
    else:
        try:
            base64.b64decode(params["imageBase64"], validate=True)
        except (ValueError, TypeError):
            raise ValueError("imageBase64 must contain pure Base64, without a data URI prefix.") from None
    if "topK" in params and (type(params["topK"]) is not int or not 1 <= params["topK"] <= 200):
        raise ValueError("topK must be an integer from 1 to 200.")
    if "semanticRerank" in params and type(params["semanticRerank"]) is not bool:
        raise ValueError("semanticRerank must be a boolean.")
    for field, maximum, pattern in (("regions", 64, r"[A-Za-z]{2}"), ("jurisdictionCodes", 32, r"[A-Za-z]{2,8}"), ("topLoc", 32, r"[0-9]{2}"), ("locarnoClasses", 64, r"[0-9]{2}-[0-9]{2}")):
        if field in params:
            values = params[field]
            if not isinstance(values, list) or len(values) > maximum or any(not isinstance(v, str) or not re.fullmatch(pattern, v) for v in values) or len(set(values)) != len(values):
                raise ValueError(f"{field} must be an array of at most {maximum} distinct strings matching {pattern}.")
    if "patentStatus" in params:
        values = params["patentStatus"]
        if not isinstance(values, list) or not 1 <= len(values) <= 2 or any(type(v) is not int or v not in (0, 1) for v in values) or len(set(values)) != len(values):
            raise ValueError("patentStatus must be [0], [1], [0,1] or omitted.")


def business(result):
    if not isinstance(result, dict) or type(result.get("code")) is not int or result["code"] != 0:
        raise ValueError("Nexscope platform failure; inspect the saved response. HTTP 200 alone is not success.")
    gateway = result.get("data")
    upstream = gateway.get("data") if isinstance(gateway, dict) else None
    if not isinstance(upstream, dict) or "error" in upstream or "error" in gateway or upstream.get("code") != "OK":
        raise ValueError("Source retrieval did not succeed; this is not an empty candidate list.")
    data = upstream.get("data")
    if not isinstance(data, dict) or not isinstance(data.get("candidates"), list):
        raise ValueError("Missing candidates object; do not treat malformed data as zero matches.")
    return data


def agent_table(result):
    """Map the provider gateway envelope to one Agent table after business validation."""
    data = business(result)
    gateway = result["data"]
    upstream = gateway["data"]
    rows = data["candidates"]
    if not rows or any(not isinstance(row, dict) or ("title" in row and "designTitle" in row)
                       for row in rows):
        return None
    upstream_meta = {key: value for key, value in upstream.items() if key != "data"}
    business_meta = {key: value for key, value in data.items() if key != "candidates"}
    if "dataMeta" in gateway or not upstream_meta.keys().isdisjoint(business_meta):
        return None
    fields = dict.fromkeys(key for row in rows for key in row)
    columns = gateway.get("columns", [{"field": field, "title": field} for field in fields])
    if not isinstance(columns, list) or any(not isinstance(column, dict) for column in columns):
        return None
    root_fields = {key: value for key, value in gateway.items() if key != "nexscopeGatewayStatus"}
    status = gateway.get("nexscopeGatewayStatus")
    if isinstance(status, dict):
        for key in ("errcode", "errmsg"):
            if key in status:
                root_fields[key] = status[key]
    return {
        **root_fields,
        "dataMeta": {**upstream_meta, **business_meta},
        "columns": [
            {**column, "field": "designTitle", "title": "Title"}
            if column.get("field") == "title" else column
            for column in columns
        ],
        "data": [
            {("designTitle" if key == "title" else key): value for key, value in row.items()}
            for row in rows
        ],
    }


def write_agent_table(folder, result):
    table = agent_table(result)
    if table is None:
        return {}
    path = folder / ("agent-table-" + uuid.uuid4().hex + ".json")
    with path.open("x", encoding="utf-8") as stream:
        json.dump(table, stream, ensure_ascii=False, indent=2)
    return {"agentFile": str(path)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--params-file", required=True, help="UTF-8 JSON; BOM accepted. Do not store credentials.")
    parser.add_argument("--out", default="nexscope/design-similarity")
    parser.add_argument("--execute", action="store_true", help="Send one approved request. Invoking the API consumes credits.")
    parser.add_argument("--no-cache", action="store_true", help="Refresh deliberately; may consume credits again.")
    parser.add_argument("--inline", action="store_true")
    args = parser.parse_args()
    params = json.loads(Path(args.params_file).read_text(encoding="utf-8-sig"))
    validate(params)
    if not args.execute:
        print(json.dumps({"mode": "plan", "endpoint": PATH, "fields": sorted(params), "topK": params.get("topK", 20), "note": "No request sent. Invoking the API consumes credits."}))
        return
    key = os.environ.get("NEXSCOPE_API_KEY")
    if not key:
        raise ValueError("Set NEXSCOPE_API_KEY. Do not pass other credentials.")
    if any(ord(c) < 32 or ord(c) > 126 for c in key):
        raise ValueError("NEXSCOPE_API_KEY must be an ASCII header value.")
    origin = os.environ.get("NEXSCOPE_PROXY_BASE", "https://api.nexscope.ai").rstrip("/")
    url = urllib.parse.urlsplit(origin)
    if url.scheme not in {"http", "https"} or not url.hostname or url.username or url.password or url.query or url.fragment or url.path not in {"", "/"}:
        raise ValueError("NEXSCOPE_PROXY_BASE must be an origin without credentials or a path.")
    if url.scheme != "https" and url.hostname not in {"127.0.0.1", "localhost", "::1"}:
        raise ValueError("Use HTTPS except for a local test server.")
    folder = Path(args.out).resolve()
    folder.mkdir(parents=True, exist_ok=True)
    fingerprint = hashlib.sha256((origin + PATH + hashlib.sha256(key.encode()).hexdigest() + json.dumps(params, sort_keys=True)).encode()).hexdigest()
    cache = folder / ("cache-" + fingerprint + ".json")
    rerank = params.get("semanticRerank", False)
    use_cache = not args.no_cache and not rerank
    if use_cache and cache.exists() and 0 <= time.time() - cache.stat().st_mtime < 86400:
        saved = json.loads(cache.read_text(encoding="utf-8"))
        data = business(saved["response"])
        print(json.dumps({"cacheHit": True, "newRequest": False, "file": str(cache), "candidateCount": len(data["candidates"]), "note": "Cached fees belong to the original request; key validity has not been rechecked online.", **write_agent_table(folder, saved["response"])}))
        return
    path = folder / ("result-" + uuid.uuid4().hex + ".json")
    with path.open("x", encoding="utf-8") as stream:
        request = urllib.request.Request(origin + PATH, method="POST", data=json.dumps(params).encode(),
            headers={"Authorization": "Bearer " + key, "Content-Type": "application/json",
                     "User-Agent": "Nexscope-Design-Similarity/1.0", GATEWAY_STATUS_HEADER: "1"})
        try:
            with urllib.request.build_opener(NoRedirect).open(request, timeout=150) as response:
                result = json.loads(response.read().decode("utf-8"))
                receipt = {h: response.headers.get(h) for h in ("X-Cost-Credit", "X-Cost-Token", "X-Trace-Id") if response.headers.get(h) is not None}
                saved = {"response": result, "billingHeaders": receipt}
                json.dump(saved, stream, ensure_ascii=False, indent=2)
        except urllib.error.HTTPError as error:
            json.dump({"httpStatus": error.code, "error": "HTTP failure. No retry or redirect."}, stream)
            raise ValueError(f"HTTP {error.code}; see {path}. 401: Nexscope authentication; 402: insufficient credits.") from None
        except (ValueError, OSError) as error:
            stream.seek(0)
            stream.truncate()
            json.dump({"error": "Transport or malformed response. No automatic retry."}, stream)
            raise ValueError(f"Request failed; see {path}. Do not resubmit automatically.") from error
    data = business(result)
    if not rerank:
        cache.write_text(json.dumps(saved, ensure_ascii=False, indent=2), encoding="utf-8")
    table_file = write_agent_table(folder, result)
    if args.inline:
        print(json.dumps(saved, ensure_ascii=False))
    else:
        print(json.dumps({"file": str(path), "candidateCount": len(data["candidates"]), "candidates": data["candidates"][:3],
                          "coverage": data.get("coverage"), "warnings": data.get("warnings"), "billingHeaders": receipt,
                          **table_file}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        print("Error: " + str(error), file=sys.stderr)
        raise SystemExit(1)
