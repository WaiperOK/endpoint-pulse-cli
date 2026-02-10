from __future__ import annotations

import time
import urllib.error
import urllib.request


def probe(url: str, *, timeout_s: float = 5.0, method: str = "GET") -> dict:
    start = time.perf_counter()
    req = urllib.request.Request(url, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            status = getattr(resp, "status", None) or resp.getcode()
            resp.read(256)
        ok = True
        err = None
    except urllib.error.HTTPError as e:
        status = e.code
        ok = False
        err = str(e)
    except Exception as e:  # noqa: BLE001
        status = None
        ok = False
        err = str(e)

    elapsed_ms = (time.perf_counter() - start) * 1000.0
    return {"url": url, "ok": ok, "status": status, "latency_ms": round(elapsed_ms, 2), "error": err}
