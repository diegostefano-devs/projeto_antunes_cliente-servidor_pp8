from mysql.connector import Error, IntegrityError
from conexao import conectar

def validar_pessoa(cpf, telefone):
    cpf = str(cpf).replace(".", "").replace("-", "").strip()
    if not cpf.isdigit() or len(cpf) != 11:
        raise ValueError("CPF deve ter 11 números.")
    
    if not telefone.isdigit() or len(telefone) != 11:
        raise ValueError("Telefone deve ter 11 números.")

    return cpf, telefone

def cadastrar(cpf, nome, telefone):

    cpf, telefone = validar_pessoa(cpf, telefone)
    
    con = conectar()
    cursor = con.cursor()
    sql = "INSERT INTO clientes (cpf, nome, telefone) VALUES (%s, %s, %s)"
    try:
        cursor.execute(sql, (cpf, nome, telefone))
        con.commit()
        return cursor.lastrowid
    except IntegrityError:
        con.rollback()
        raise ValueError("Este CPF já consta no banco de dados.")
    except Error as erro:
        con.rollback()
        raise RuntimeError(f"Erro ao cadastrar cliente: {erro}")
    finally:
        cursor.close()
        con.close()


def listar():
    con = conectar()
    cursor = con.cursor()
    sql = "SELECT id, cpf, nome, telefone FROM clientes ORDER BY id"
    try:
        cursor.execute(sql)
        linhas = cursor.fetchall()
        lista = []
        for linha in linhas:
            lista.append({
                "id": linha[0],
                "cpf": linha[1],
                "nome": linha[2],
                "telefone": linha[3],
            })
        return lista
    except Error as erro:
        raise RuntimeError(f"Erro ao listar clientes: {erro}")
    finally:
        cursor.close()
        con.close()


def atualizar(id_cliente, cpf, nome, telefone):
    cpf, telefone = validar_pessoa(cpf, telefone)

    con = conectar()
    cursor = con.cursor()
    sql = "UPDATE clientes SET cpf = %s, nome = %s, telefone = %s WHERE id = %s"
    try:
        cursor.execute(sql, (cpf, nome, telefone, id_cliente))
        con.commit()
        return cursor.rowcount
    except IntegrityError:
        con.rollback()
        raise ValueError("Este CPF já consta no banco de dados.")
    except Error as erro:
        con.rollback()
        raise RuntimeError(f"Erro ao atualizar cliente: {erro}")
    finally:
        cursor.close()
        con.close()


def excluir(id_cliente):
    con = conectar()
    cursor = con.cursor()
    sql = "DELETE FROM clientes WHERE id = %s"
    try:
        cursor.execute(sql, (id_cliente,))
        con.commit()
        return cursor.rowcount
    except Error as erro:
        con.rollback()
        raise RuntimeError(f"Erro ao excluir cliente: {erro}")
    finally:
        cursor.close()
        con.close()