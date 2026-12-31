def guardar(conexion, equipo_id, estado, latencia):
    with conexion, conexion.cursor() as cur:
        cur.execute(
            "INSERT INTO chequeos (id_equipo, estado, latencia) "
            "VALUES (%s, %s, %s)",
            (equipo_id, estado, latencia)
        )