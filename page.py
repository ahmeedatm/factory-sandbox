"""La page d'accueil du bac : `python3 page.py <port>` la sert."""
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

import panier


def accueil():
    lignes = "".join(f"<li>{nom} : {prix} €</li>" for nom, prix in panier.articles())
    return f"<!doctype html><meta charset=utf-8><title>Bac</title><h1>Panier du bac</h1><ul>{lignes}</ul>"


class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(accueil().encode())


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", int(sys.argv[1])), Page).serve_forever()
