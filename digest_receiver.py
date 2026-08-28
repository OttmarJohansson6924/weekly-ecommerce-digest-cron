"""A small local task endpoint for inspecting a scheduled digest delivery."""
from http.server import BaseHTTPRequestHandler, HTTPServer


class DigestTaskHandler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        if self.path != "/weekly-ecommerce-digest":
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", "0"))
        self.rfile.read(length)
        print("Preparing this week's e-commerce creator digest.")
        self.send_response(204)
        self.end_headers()

    def log_message(self, format: str, *args: object) -> None:
        return


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), DigestTaskHandler)
    print("Digest task receiver listening on port 8080")
    server.serve_forever()
