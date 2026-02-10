import http.server
import threading
import unittest

from http_healthcheck_cli.check import probe


class TestProbe(unittest.TestCase):
    def test_probe_local_server(self) -> None:
        handler = http.server.SimpleHTTPRequestHandler
        httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        port = httpd.server_address[1]

        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            r = probe(f"http://127.0.0.1:{port}/", timeout_s=2.0)
            self.assertIn(r["status"], (200, 404))
            self.assertIn("latency_ms", r)
        finally:
            httpd.shutdown()
            httpd.server_close()


if __name__ == "__main__":
    unittest.main()
