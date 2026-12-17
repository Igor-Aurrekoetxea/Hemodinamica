"""Servidor local del simulador; no acepta conexiones fuera del equipo."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from pathlib import Path
import webbrowser

root = Path(__file__).resolve().parent
handler = partial(SimpleHTTPRequestHandler, directory=str(root))
try:
    with ThreadingHTTPServer(("127.0.0.1", 8765), handler) as server:
        print("Simulador: http://127.0.0.1:8765/")
        print("Pulsa Ctrl+C para cerrar el servidor.")
        webbrowser.open("http://127.0.0.1:8765/")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
except OSError as exc:
    print("No se pudo iniciar el servidor local:", exc)
    input("Pulsa Intro para salir.")
