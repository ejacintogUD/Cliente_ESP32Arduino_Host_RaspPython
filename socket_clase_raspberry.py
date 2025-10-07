#!/usr/bin/env python3
"""
Simple TCP server for Raspberry Pi / PC to talk with the ESP32 TCP client.
- Listens on 192.168.2.23:2024 by default (configurable)
- Accepts multiple clients (thread per client)
- Prints received lines and replies with an echo prefix

Usage:
    python server_tcp.py --host 192.168.2.23 --port 2024

Works on Linux (Raspberry Pi) and Windows 10/11 with Python 3.7+
"""

import socket
import threading
import argparse
import sys

BUFFER_SIZE = 1024


def handle_client(conn, addr):
    print(f"[+] Nueva conexión desde {addr}")
    with conn:
        while True:
            try:
                data = conn.recv(BUFFER_SIZE)
            except ConnectionResetError:
                print(f"[-] Conexión reiniciada por {addr}")
                break
            if not data:
                print(f"[-] Cliente {addr} desconectado")
                break
            # Trataremos los datos como texto utf-8
            try:
                text = data.decode('utf-8', errors='ignore')
            except Exception:
                text = '<no-utf8-dat>'a
            text = text.strip()
            if text:
                print(f"< {addr}  {text}")
                # No enviar respuesta (eco eliminado)
    print(f"[.] Handler finalizado para {addr}")


def run_server(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((host, port))
        s.listen(5)
        print(f"Servidor TCP escuchando en {host}:{port}")
        try:
            while True:
                conn, addr = s.accept()
                t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
                t.start()
        except KeyboardInterrupt:
            print('\nServidor detenido por usuario')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Simple TCP server for ESP/clients')
    parser.add_argument('--host', default='192.168.2.23', help='Host to bind to (default 192.168.2.23)')
    parser.add_argument('--port', type=int, default=12345, help='Port to bind to (default 2024)')
    args = parser.parse_args()

    run_server(args.host, args.port)
