#!/usr/bin/env python3
"""TapisButir — Simple HTTP Server (Python)
Jalankan: python serve.py
Lalu buka browser: http://localhost:5173
"""
import http.server, os, sys

PORT = 5173
DIR  = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)
    def log_message(self, fmt, *args):
        print(f"  {args[1]} {args[0].split()[1]}")

os.chdir(DIR)
print(f"""
  TapisButir Dev Server (Python)
  ──────────────────────────────────────
  Aplikasi  : http://localhost:{PORT}/
  Unit Test : http://localhost:{PORT}/test.html
  Tekan Ctrl+C untuk berhenti
""")

with http.server.HTTPServer(("", PORT), Handler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server dihentikan.")
