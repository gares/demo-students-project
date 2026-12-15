#!/usr/bin/env python3
"""Serve the VsRocq extension on http://localhost:5000/, for vscode.dev.

Until VsRocq is released with its browser entry, vscode.dev can only install
it with "Developer: Install Extension From Location...", and only from
localhost (its Content Security Policy refuses other sites). This unpacks
vsrocq.vsix and serves it with the headers vscode.dev needs.

    python3 serve-extension.py [vsrocq.vsix]

Then, in vscode.dev: Developer: Install Extension From Location...,
http://localhost:5000/ (the browser asks to allow access to the local
network: allow it). Keep it running while using vscode.dev: the browser
loads the extension from it each time.
"""
import functools, http.server, sys, tempfile, zipfile

vsix = sys.argv[1] if len(sys.argv) > 1 else "vsrocq.vsix"
tmp = tempfile.mkdtemp(prefix="vsrocq-")
zipfile.ZipFile(vsix).extractall(tmp)

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cross-Origin-Resource-Policy", "cross-origin")
        super().end_headers()

    def log_message(self, *args):
        pass

server = http.server.ThreadingHTTPServer(
    ("localhost", 5000), functools.partial(Handler, directory=tmp + "/extension"))
print("Serving", vsix, "at http://localhost:5000/ (Ctrl+C to stop)", flush=True)
try:
    server.serve_forever()
except KeyboardInterrupt:
    pass
