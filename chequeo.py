import socket
import time

intervalo = 10

def chequear(host, puerto):
    try:
        inicio = time.perf_counter()

        with socket.create_connection((host, puerto), timeout=3):
            latencia = (time.perf_counter() - inicio) * 1000

        return "UP", latencia
        #print(f"UP: {host}, {puerto}, {latencia:.1f} ms")
    except OSError:
        #print(f"Down: {host}, {puerto}") 
        return "Down", None  

