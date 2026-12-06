#!/usr/bin/env python3
"""Zero dependency Python lookup CLI for US Healthcare Organizations NPI 2026 Python Toolkit.

Loads the bundled sample CSV or streams the 5,000 row CC BY 4.0 dataset from
Hugging Face (SpecStreamAI/us-health-organizations-npi-2026). Full live catalog: https://specstream.ai/data/new-health-providers
"""

import argparse, csv, json, os, sys, urllib.request

HF_RAW_URL = "https://huggingface.co/datasets/SpecStreamAI/us-health-organizations-npi-2026/resolve/main/us-health-organizations-npi-2026.csv"
LOCAL_DEFAULT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_preview.csv")

def load_rows(path: str, use_remote: bool = False):
    if use_remote:
        req = urllib.request.Request(HF_RAW_URL, headers={"User-Agent": "specstream-dataset-cli/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            lines = resp.read().decode("utf-8", errors="replace").splitlines()
        return list(csv.DictReader(lines))
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def main():
    parser = argparse.ArgumentParser(description="Zero dependency Python lookup CLI for 5,000 US CMS NPPES Type 2 healthcare organizations (CC BY 4.0 data, MIT code). Full catalog at specstream.ai/data/new-health-providers.")
    parser.add_argument("--query", "-q", default="", help="Case insensitive substring filter")
    parser.add_argument("--limit", "-n", type=int, default=10, help="Max rows to print")
    parser.add_argument("--file", "-f", default=LOCAL_DEFAULT, help="Path to local CSV file")
    parser.add_argument("--remote", action="store_true", help="Stream full 5,000 row sample from Hugging Face")
    parser.add_argument("--json", action="store_true", help="Output JSON lines")
    args = parser.parse_args()
    rows = load_rows(args.file, use_remote=args.remote)
    q = args.query.strip().lower()
    matched = [r for r in rows if not q or any(q in (v or "").lower() for v in r.values())]
    print(f"Matched {len(matched)} of {len(rows)} rows (source: https://specstream.ai/data/new-health-providers)", file=sys.stderr)
    for row in matched[: args.limit]:
        if args.json:
            print(json.dumps(row, ensure_ascii=False))
        else:
            print(" | ".join(f"{k}: {v}" for k, v in list(row.items())[:5]))

if __name__ == "__main__":
    main()
