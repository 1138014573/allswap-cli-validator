#!/usr/bin/env python3
"""Optional urlscan.io phishing-domain lookup helper for allswap-cli-validator (MIT)."""

import json
import sys
import urllib.error
import urllib.parse
import urllib.request


def check_domain(domain: str, limit: int = 5) -> dict:
    """Query urlscan.io public Search API v1 for recent scans of a domain."""
    clean_domain = domain.strip().lower().removeprefix("https://").removeprefix("http://").split("/")[0]
    query = urllib.parse.urlencode({"q": f"domain:{clean_domain}", "size": limit})
    url = f"https://urlscan.io/api/v1/search/?{query}"
    req = urllib.request.Request(url, headers={"User-Agent": "allswap-cli-validator/1.1"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    results = data.get("results", [])
    return {
        "domain": clean_domain,
        "total_scans": data.get("total", len(results)),
        "recent": [
            {
                "task_time": r.get("task", {}).get("time"),
                "url": r.get("page", {}).get("url"),
                "ip": r.get("page", {}).get("ip"),
                "result_api": r.get("result"),
            }
            for r in results
        ],
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/urlscan_domain_check.py <domain>", file=sys.stderr)
        sys.exit(2)
    try:
        summary = check_domain(sys.argv[1])
        print(json.dumps(summary, indent=2))
    except urllib.error.URLError as exc:
        print(f"urlscan.io lookup failed: {exc}", file=sys.stderr)
        sys.exit(1)
