from datetime import datetime
import time

from conexion import conectar
from chequeo import chequear
from guardar import guardar

intervalo = 10
conexion = conectar()

# obtener equipos de la bdd
with conexion, conexion.cursor() as cur:
    cur.execute("SELECT id, nombre, host, puerto FROM equipos ORDER BY id")
    equipos = cur.fetchall()

try:
    while True:
       ahora = datetime.now().strftime("%H:%M:%S")
       print(f"---{ahora}---")

       for equipo_id, nombre, host, puerto in equipos:
           estado, latencia = chequear(host, puerto)
           guardar(conexion, equipo_id, estado, latencia)

           if estado == "UP":
               print(f"{nombre}: {estado} ({latencia:.1f} ms)")
           else:
               print(f"{nombre}: {estado}")

       time.sleep(intervalo)

except KeyboardInterrupt:
    print("Monitor dtenido")