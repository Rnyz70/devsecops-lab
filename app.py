import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import html

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        name = query.get("name", ["friend"])[0]
        page = "<h1>Hello " + html.escape(name) + "</h1>"
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(page.encode())

port = int(os.environ.get("PORT", 8000))
HTTPServer(("0.0.0.0", port), Handler).serve_forever()
