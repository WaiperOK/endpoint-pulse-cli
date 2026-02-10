from __future__ import annotations

import argparse
import json
import sys

from .check import probe


def _read_urls_file(path: str) -> list[str]:
    urls: list[str] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            raw = line.strip()
            if not raw or raw.startswith("#"):
                continue
            urls.append(raw)
    return urls


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="http-healthcheck-cli")
    p.add_argument("urls", nargs="*")
    p.add_argument("-f", "--file", help="File with URLs, one per line")
    p.add_argument("--timeout", type=float, default=5.0)
    p.add_argument("--method", default="GET", choices=["GET", "HEAD"])
    p.add_argument("--json", action="store_true")
    ns = p.parse_args(argv)

    targets: list[str] = []
    if ns.file:
        targets.extend(_read_urls_file(ns.file))
    targets.extend(ns.urls)

    if not targets:
        p.error("Provide URLs or --file")

    results = [probe(u, timeout_s=ns.timeout, method=ns.method) for u in targets]
    if ns.json:
        json.dump(results, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0

    for r in results:
        status = r.get("status")
        sys.stdout.write(f"{r['url']}\t{status}\t{r['latency_ms']}ms\t{'OK' if r['ok'] else 'FAIL'}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
