from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from urllib.request import urlopen


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.respond(200, {"status": "ok", "service": "orders"})
        elif self.path == "/":
            catalog_url = os.getenv("CATALOG_URL", "http://catalog:8080")
            try:
                with urlopen(catalog_url, timeout=2) as response:
                    catalog = json.loads(response.read())
                self.respond(200, {
                    "service": "orders-api",
                    "message": "Sample order service",
                    "catalog_available": True,
                    "catalog_items": len(catalog.get("items", []))
                })
            except Exception:
                self.respond(503, {
                    "service": "orders-api",
                    "catalog_available": False
                })
        else:
            self.respond(404, {"error": "not_found"})

    def respond(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
