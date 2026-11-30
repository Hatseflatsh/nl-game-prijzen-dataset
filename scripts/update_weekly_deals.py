#!/usr/bin/env python3
"""Fetch weekly open-data deals from https://gocdkey.nl/api/v1/deals.json and update CSV snapshots."""
from __future__ import annotations

import csv
import datetime as dt
import json
import pathlib
import re
import urllib.request

API_URL = "https://gocdkey.nl/api/v1/deals.json"
USER_AGENT = "GoCDKeyOpenDataBot/1.0 (+https://gocdkey.nl/data)"
FIELDNAMES = [
    "title",
    "slug",
    "platform",
    "current_price_eur",
    "regular_price_eur",
    "discount_pct",
    "store",
    "url",
    "measured_date",
]


def fetch_deals() -> list[dict]:
    req = urllib.request.Request(
        API_URL,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    deals = payload.get("deals") if isinstance(payload, dict) else payload
    if not isinstance(deals, list) or not deals:
        raise RuntimeError("No deals returned from /api/v1/deals.json")
    return deals


def write_csv(path: pathlib.Path, deals: list[dict], today: str) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for d in deals:
            writer.writerow(
                {
                    "title": d.get("title", ""),
                    "slug": d.get("slug", ""),
                    "platform": d.get("platform", "pc"),
                    "current_price_eur": d.get("price_eur", ""),
                    "regular_price_eur": d.get("regular_price_eur", ""),
                    "discount_pct": d.get("discount_percent", ""),
                    "store": d.get("store", ""),
                    "url": d.get("url", ""),
                    "measured_date": today,
                }
            )


def update_readme(root: pathlib.Path, today: str, count: int) -> None:
    readme = root / "README.md"
    text = readme.read_text(encoding="utf-8")
    row = f"| [Actuele top {count} deals (wekelijks bijgewerkt)](deals-latest.csv) | Laatste automatische weekexport uit `/api/v1/deals.json` (archief: [`deals-{today}.csv`](deals-{today}.csv)) | {today} |"
    pattern = re.compile(r"^\|\s*\[Actuele top .*?\]\(deals-latest\.csv\).*$", re.MULTILINE)
    if pattern.search(text):
        new_text = pattern.sub(row, text, count=1)
    else:
        anchor = "| --- | --- | --- |"
        if anchor not in text:
            return
        new_text = text.replace(anchor, f"{anchor}\n{row}", 1)
    if new_text != text:
        readme.write_text(new_text, encoding="utf-8")


def main() -> None:
    root = pathlib.Path(__file__).resolve().parent.parent
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    deals = fetch_deals()
    write_csv(root / "deals-latest.csv", deals, today)
    write_csv(root / f"deals-{today}.csv", deals, today)
    update_readme(root, today, len(deals))
    print(f"Wrote {len(deals)} deals for {today}")


if __name__ == "__main__":
    main()
