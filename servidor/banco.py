import mysql.connector
from mysql.connector import Error

CONFIG = {
    "host": 'localhost',
    "port" : 3306,
    "user" : "root",
    "password" : "sua senha",
    "database" : "assistencia_tecnica"
}

TABELAS_PERMITIDAS = {
    "clientes": "ORDER BY id",
    "tecnicos": "ORDER BY id",
    "pecas": "ORDER BY id",
    "ordens_servico": "ORDER BY id",
    "itens_ordem": "ORDER BY id_os, id_peca",
    "peca_encomendada": "ORDER BY id_os, nome",
}

def conectar():
    try: 
        conexao = mysql.connector.connect(**CONFIG)
        if conexao.is_connected:
            return conexao
        raise Error("Não foi possível estabelecer conexão.")
    except Error as erro:
        print(f"Erro ao conectar ao banco de dados: {erro}")
        raise

def listar(tabela):
    if tabela not in TABELAS_PERMITIDAS:
        raise ValueError(f"Tabela não existe: {tabela}")
    ordem = TABELAS_PERMITIDAS[tabela]
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)
    try:
        cursor.execute(f"SELECT * FROM {tabela} {ordem}")
        return cursor.fetchall()
    finally:
        cursor.close()
        conexao.close()