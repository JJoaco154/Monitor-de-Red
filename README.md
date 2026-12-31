# Monitor de Red

Monitor en Python que verifica puertos TCP, mide la latencia y guarda el historial en PostgreSQL.

## Funcionalidades

- Chequea varios equipos cada 10 segundos
- Indica si están `UP` o `DOWN`
- Mide la latencia en milisegundos
- Guarda cada chequeo en la base de datos

## Tecnologías

- Python 3
- PostgreSQL
- psycopg2

## Estructura

| Archivo | Función |
|---|---|
| `main.py` | Programa principal |
| `conexion.py` | Conexión a PostgreSQL |
| `chequeo.py` | Verifica host y puerto |
| `guardar.py` | Inserta los resultados |
| `esquema.sql` | Crea las tablas y carga equipos de ejemplo |

## Instalación

1. Clonar el repositorio.
2. Instalar la dependencia:

   ```bash
   pip install psycopg2-binary
   ```

3. Crear la base de datos en PostgreSQL:

   ```sql
   CREATE DATABASE monitor_red;
   ```

4. Ejecutar `esquema.sql` conectado a `monitor_red`.

## Uso

```bash
py main.py
```

El programa pide la contraseña del usuario `postgres`. Para detenerlo, presionar `Ctrl+C`.

## Próximas mejoras

- Alertas por Telegram
- Reportes de disponibilidad y latencia
- Docker
