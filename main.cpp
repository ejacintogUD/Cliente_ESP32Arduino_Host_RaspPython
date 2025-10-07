
import socket
import threading
import sys

BUFFER_SIZE = 1024

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('0.0.0.0', 2024))
s.listen(5)
print("Servidor TCP escuchando en puerto 2024")

(sc, addr) = s.accept()
print(f"Conexión aceptada de {addr}")

while True
{
    data = sc.recv(BUFFER_SIZE)
    if not data:
        break
    print(f"Recibido: {data.decode().strip()}")
}

sc.close()
s.close()
