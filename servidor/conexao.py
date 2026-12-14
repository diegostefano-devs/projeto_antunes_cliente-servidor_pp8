import mysql.connector
from mysql.connector import Error


CONFIG = {
    "host": 'localhost',
    "port" : 3306,
    "user" : "seu_usuario",
    "password" : "sua_senha",
    "database" : "assistencia_tecnica"
}

def conectar():
    try: 
        return mysql.connector.connect(**CONFIG)
    except Error as erro:
        print(f"Erro ao conectar ao banco de dados: {erro}")
        raise

