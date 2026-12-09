#!/usr/bin/env python3
"""Servidor local que imita o GitHub Pages: URL sem .html funciona e
endereço inexistente mostra o 404.html. Uso: python3 tools/serve.py [porta]"""
import http.server, os, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def do_GET(self):
        path = self.path.split('?')[0].split('#')[0]
        fs = os.path.join(ROOT, path.lstrip('/'))
        if not os.path.exists(fs) and os.path.isfile(fs + '.html'):
            self.path = path + '.html' + (('?' + self.path.split('?', 1)[1]) if '?' in self.path else '')
        super().do_GET()

    def send_error(self, code, message=None, explain=None):
        if code == 404 and os.path.isfile(os.path.join(ROOT, '404.html')):
            body = open(os.path.join(ROOT, '404.html'), 'rb').read()
            self.send_response(404)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            if self.command != 'HEAD':
                self.wfile.write(body)
        else:
            super().send_error(code, message, explain)

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    print(f'http://localhost:{port}/preview/')
    http.server.ThreadingHTTPServer(('', port), H).serve_forever()
