import psycopg2    
from getpass import getpass

def conectar():
    return psycopg2.connect(
    host="localhost",
    dbname="monitor_red",
    user="postgres",
    password=getpass("Contraseña de PostgreSQL: ")
)