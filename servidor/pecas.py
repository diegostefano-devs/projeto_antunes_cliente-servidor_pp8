from decimal import Decimal, InvalidOperation
from mysql.connector import Error, IntegrityError
from conexao import conectar


def normalizar_quantidade(quantidade):
    try:
        qtd = int(quantidade)
    except (TypeError, ValueError) as erro:
        raise ValueError("A quantidade deve ser um número!") from erro
    if qtd < 0:
        raise ValueError("A quantidade não pode ser negativa!")
    return qtd

def normalizar_preco(preco):
    try:
        valor = Decimal(str(preco))
    except (InvalidOperation, TypeError, ValueError) as erro:
        raise ValueError("O preço deve ser um número valido!") from erro
    if valor < 0:
        raise ValueError("O preço não pode ser negativo!")
    return valor

def cadastrar(nome, categoria, quantidade, estado, preco):
    qtd = normalizar_quantidade(quantidade)
    valor_preco = normalizar_preco(preco)

    con = conectar()
    cursor = con.cursor()
    sql = """
        INSERT INTO pecas (nome, categoria, quantidade, estado, preco)
        VALUES (%s, %s, %s, %s, %s)
    """
    try:
        cursor.execute(sql, (nome, categoria, qtd, estado, valor_preco))
        con.commit()
        return cursor.lastrowid
    except IntegrityError as erro:
        con.rollback()
        raise ValueError(f"Erro ao cadastrar: {erro}") from erro
    except Error as erro:
        con.rollback()
        raise RuntimeError(f"Erro ao cadastrar: {erro}") from erro
    finally:
        cursor.close()
        con.close()

def listar():
    con = conectar()
    cursor = con.cursor()
    sql = "SELECT id, nome, categoria, quantidade, estado, preco FROM pecas ORDER BY id"
    try:
        cursor.execute(sql)
        linhas = cursor.fetchall()
        lista = []
        for linha in linhas:
            lista.append({
                "id": linha[0],
                "nome": linha[1],
                "categoria": linha[2],
                "quantidade": linha[3],
                "estado": linha[4],
                "preco": float(linha[5]) if linha[5] is not None else None,
            })
        return lista
    except Error as erro:
        raise RuntimeError(f"Erro ao listar peças: {erro}") from erro
    finally:
        cursor.close()
        con.close()

def atualizar(id_peca, nome, categoria, quantidade, estado, preco):
    qtd = normalizar_quantidade(quantidade)
    valor_preco = normalizar_preco(preco)

    con = conectar()
    cursor = con.cursor()
    sql = """
        UPDATE pecas
        SET nome = %s, categoria = %s, quantidade = %s, estado = %s, preco = %s
        WHERE id = %s
    """
    try:
        cursor.execute(sql, (nome, categoria, qtd, estado, valor_preco, id_peca))
        con.commit()
        return cursor.rowcount
    except IntegrityError as erro:
        con.rollback()
        raise ValueError(f"Erro de integridade ao atualizar peça: {erro}") from erro
    except Error as erro:
        con.rollback()
        raise RuntimeError(f"Erro ao atualizar peça: {erro}") from erro
    finally:
        cursor.close()
        con.close()

def excluir(id_peca):
    con = conectar()
    cursor = con.cursor()
    sql = "DELETE FROM pecas WHERE id = %s"
    try:
        cursor.execute(sql, (id_peca,))
        con.commit()
        return cursor.rowcount
    except Error as erro:
        con.rollback()
        raise RuntimeError(f"Erro ao excluir peça: {erro}") from erro
    finally:
        cursor.close()
        con.close()