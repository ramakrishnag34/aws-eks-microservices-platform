from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.respond(200, {"status": "ok", "service": "catalog"})
        elif self.path == "/":
            self.respond(200, {"service": "catalog-api", "items": [
                {"id": "sku-100", "name": "DevOps Starter Kit"},
                {"id": "sku-200", "name": "Cloud Native Handbook"}
            ]})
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
