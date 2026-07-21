"""A tiny echo server.

It listens for HTTP requests and returns whatever message you sent back
to you. The body of the request is echoed for POST/PUT; for GET requests
the `msg` query parameter (or the path) is echoed instead.
"""
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "8080"))


class EchoHandler(BaseHTTPRequestHandler):
    def _echo(self, message: bytes) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(message)))
        self.end_headers()
        self.wfile.write(message)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        if "msg" in params:
            message = "\n".join(params["msg"])
        else:
            # Echo the path (minus the leading slash) if no msg param given.
            message = parsed.path.lstrip("/") or "Send me a message and I'll echo it back."
        self._echo(message.encode("utf-8"))

    def _echo_body(self) -> None:
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length) if length else b""
        self._echo(body)

    do_POST = _echo_body
    do_PUT = _echo_body

    def log_message(self, fmt: str, *args) -> None:
        # Keep container logs readable.
        print("%s - %s" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), EchoHandler)
    print(f"Echo server listening on {HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()
