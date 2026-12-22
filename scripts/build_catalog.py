#!/usr/bin/env python3
"""Rebuild data/catalog.json from the live GitHub API.

Usage:
    GITHUB_TOKEN=... python3 scripts/build_catalog.py

A repository with no field in scripts/taxonomy.py is left out and named in the
log of the run, so one new repository does not hold back the rest of the page.
"""

import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from taxonomy import ASSIGN, DOMAINS, left_out, maturity  # noqa: E402

ACCOUNT = "SiteQ8"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "catalog.json"
WORDS = ROOT / "data" / "descriptions.en.json"


def fetch_repos(token):
    repos, page = [], 1
    while True:
        url = (
            f"https://api.github.com/users/{ACCOUNT}/repos"
            f"?per_page=100&page={page}&sort=updated"
        )
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        if token:
            req.add_header("Authorization", f"token {token}")
        with urllib.request.urlopen(req) as resp:
            batch = json.load(resp)
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return repos


DASHES = {0x2012: "-", 0x2013: "-", 0x2014: "-", 0x2015: "-"}


# Kuwaiti commercial brands never reach the catalogue; a description that names one is mapped to generic wording.
BRANDS = [(re.compile(r"\bK-?NET\b", re.I), "debit card"), (re.compile("كي نت"), "بطاقة السحب الآلي")]


def clean(text):
    """Strip Unicode dashes and brand names that arrive with upstream GitHub descriptions."""
    text = (text or "").translate(DASHES).strip()
    for pattern, generic in BRANDS:
        text = pattern.sub(generic, text)
    return text


def build(repos, words):
    """The words of the catalogue come first; the line on GitHub is used where we have none."""
    originals, mirrors, missing = [], [], []

    for r in sorted(repos, key=lambda x: x["name"].lower()):
        name = r["name"]
        if left_out(name):
            continue
        if r["fork"]:
            mirrors.append({"name": name, "url": r["html_url"]})
            continue
        domain = ASSIGN.get(name)
        if domain is None:
            missing.append(name)
            continue
        originals.append({
            "name": name,
            "domain": domain,
            "description": words.get(name) or clean(r["description"]),
            "language": r["language"] or "",
            "stars": r["stargazers_count"],
            "size_kb": r["size"],
            "url": r["html_url"],
            "pages": f"https://{ACCOUNT.lower()}.github.io/{name}/" if r["has_pages"] else "",
            "license": (r["license"] or {}).get("spdx_id", "") if r.get("license") else "",
            "topics": r.get("topics") or [],
            "updated": r["pushed_at"][:10],
            "maturity": maturity(r),
        })

    for m in missing:
        print(f"::warning::{m} has no field in scripts/taxonomy.py and is not on the page")

    return {
        "account": ACCOUNT,
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "domains": [
            {"id": d[0], "en": d[1], "ar": d[2], "en_desc": d[3], "ar_desc": d[4]}
            for d in DOMAINS
        ],
        "projects": originals,
        "mirrors": sorted(mirrors, key=lambda x: x["name"].lower()),
        "stats": {
            "projects": len(originals),
            "mirrors": len(mirrors),
            "stars": sum(p["stars"] for p in originals),
            "licensed": sum(1 for p in originals if p["license"] and p["license"] != "NOASSERTION"),
            "with_site": sum(1 for p in originals if p["pages"]),
            "flagship": sum(1 for p in originals if p["maturity"] == "flagship"),
        },
    }


def main():
    token = os.environ.get("GITHUB_TOKEN", "")
    words = json.loads(WORDS.read_text(encoding="utf-8"))
    catalog = build(fetch_repos(token), words)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    s = catalog["stats"]
    print(f"Catalogue written to {OUT.relative_to(ROOT)}")
    print(f"  projects   {s['projects']}")
    print(f"  mirrors    {s['mirrors']}")
    print(f"  licensed   {s['licensed']}/{s['projects']}")
    print(f"  with site  {s['with_site']}/{s['projects']}")


if __name__ == "__main__":
    main()
