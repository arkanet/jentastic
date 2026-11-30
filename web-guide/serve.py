#!/usr/bin/env python3
"""Server locale per la guida Nexus."""

import argparse
import errno
import socket
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


def make_handler(document):
    class GuideHandler(BaseHTTPRequestHandler):
        def serve(self, head=False):
            route = urlsplit(self.path).path
            if route == "/favicon.ico":
                self.send_response(204)
                self.end_headers()
                return
            if route not in ("/", "/index.html"):
                self.send_error(404, "Pagina non presente nella guida")
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Disposition", 'inline; filename="index.html"')
            self.send_header("Content-Length", str(len(document)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            if not head:
                self.wfile.write(document)

        def do_GET(self):
            self.serve()

        def do_HEAD(self):
            self.serve(head=True)

        def log_message(self, *args):
            pass

    return GuideHandler


def locate_guide(folder):
    path = folder / "index.html"
    if not path.is_file():
        raise FileNotFoundError("Manca index.html: esegui python3 build.py")
    return path


def lan_addresses():
    try:
        addresses = {
            entry[4][0]
            for entry in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET)
        }
    except OSError:
        return []
    return sorted(
        ip for ip in addresses if not ip.startswith("127.") and ip != "0.0.0.0"
    )


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Apri la guida Nexus nel browser tramite un indirizzo locale."
    )
    parser.add_argument(
        "--lan",
        action="store_true",
        help="Rendi la guida accessibile anche al telefono sulla stessa rete locale.",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8765,
        help="Porta locale (predefinita: 8765; 0 = automatica).",
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Mostra gli indirizzi senza aprire automaticamente il browser.",
    )
    args = parser.parse_args(argv)
    if not 0 <= args.port <= 65535:
        parser.error("La porta deve essere compresa fra 0 e 65535.")
    try:
        path = locate_guide(Path(__file__).resolve().parent)
        document = path.read_bytes()
        host = "0.0.0.0" if args.lan else "127.0.0.1"
        try:
            server = ThreadingHTTPServer((host, args.port), make_handler(document))
        except OSError as exc:
            if exc.errno != errno.EADDRINUSE:
                raise
            server = ThreadingHTTPServer((host, 0), make_handler(document))
    except OSError as exc:
        print("Impossibile avviare la guida: " + str(exc), file=sys.stderr)
        return 1
    port = server.server_address[1]
    url = "http://127.0.0.1:" + str(port) + "/"
    print("\nJentastic / Nexus - guida locale\n", flush=True)
    print("Su questo computer: " + url, flush=True)
    if args.lan:
        print("\nSul telefono collegato alla stessa rete Wi-Fi:", flush=True)
        addresses = lan_addresses()
        for ip in addresses:
            print("  http://" + ip + ":" + str(port) + "/", flush=True)
        if not addresses:
            print("  http://IP_DEL_COMPUTER:" + str(port) + "/", flush=True)
            print(
                "  Leggi l’indirizzo IPv4 nelle impostazioni di rete del computer.",
                flush=True,
            )
        print(
            "  Usa l’indirizzo della rete Wi-Fi, non 127.0.0.1 sul telefono.",
            flush=True,
        )
    print("\nLascia aperta questa finestra. Per chiudere premi Ctrl+C.\n", flush=True)
    if not args.no_browser:
        try:
            webbrowser.open(url, new=2)
        except webbrowser.Error:
            pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nGuida chiusa.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
