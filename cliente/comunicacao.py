import json
import socket

sock = None
leitor = None


def conectar(ip="127.0.0.1", porta=5000, timeout=5.0):
    global sock, leitor
    fechar()
    try:
        novo_sock = socket.create_connection((ip, int(porta)), timeout=timeout)
        sock = novo_sock
        leitor = sock.makefile("r", encoding="utf-8")
        return True, f"Conectado a {ip}:{porta}"
    except OSError as erro:
        return False, f"Falha ao conectar: {erro}"


def enviar(acao, dados=None):
    if sock is None or leitor is None:
        return {"ok": False, "erro": "Nao conectado ao servidor."}

    pacote = {"acao": acao}
    if dados is not None:
        pacote["dados"] = dados

    mensagem = (json.dumps(pacote, ensure_ascii=False) + "\n").encode("utf-8")
    sock.sendall(mensagem)

    resposta = leitor.readline().strip()
    if not resposta:
        return {"ok": False, "erro": "Servidor encerrou a conexao."}

    return json.loads(resposta)


def fechar():
    global sock, leitor

    if sock is not None:
        try:
            mensagem_sair = (json.dumps({"acao": "sair"}) + "\n").encode("utf-8")
            sock.sendall(mensagem_sair)
        except OSError:
            pass

        try:
            sock.close()
        except OSError:
            pass

    if leitor is not None:
        try:
            leitor.close()
        except OSError:
            pass

    sock = None
    leitor = None


def listar_clientes(id_cliente=""):
    if id_cliente:
        return enviar("listar_cliente", {"id": id_cliente})
    return enviar("listar_cliente")


def cadastrar_cliente(nome, cpf, telefone):
    dados = {"nome": nome, "cpf": cpf, "telefone": telefone}
    return enviar("cadastrar_cliente", dados)


def atualizar_cliente(id_cliente, nome, cpf, telefone):
    dados = {"id": id_cliente, "nome": nome, "cpf": cpf, "telefone": telefone}
    return enviar("atualizar_cliente", dados)


def excluir_cliente(id_cliente):
    dados = {"id": id_cliente}
    return enviar("excluir_cliente", dados)


def listar_tecnicos(id_tecnico=""):
    if id_tecnico:
        return enviar("listar_tecnicos", {"id": id_tecnico})
    return enviar("listar_tecnicos")


def cadastrar_tecnico(nome, cpf, telefone):
    dados = {"nome": nome, "cpf": cpf, "telefone": telefone}
    return enviar("cadastrar_tecnico", dados)


def atualizar_tecnico(id_tecnico, nome, cpf, telefone):
    dados = {"id": id_tecnico, "nome": nome, "cpf": cpf, "telefone": telefone}
    return enviar("atualizar_tecnico", dados)


def excluir_tecnico(id_tecnico):
    dados = {"id": id_tecnico}
    return enviar("excluir_tecnico", dados)


def listar_pecas(id_peca=""):
    if id_peca:
        return enviar("listar_pecas", {"id": id_peca})
    return enviar("listar_pecas")


def cadastrar_peca(nome, categoria, estado, quantidade, preco):
    dados = {
        "nome": nome,
        "categoria": categoria,
        "estado": estado,
        "quantidade": int(quantidade),
        "preco": float(preco.replace(",", ".")),
    }
    return enviar("cadastrar_peca", dados)


def atualizar_peca(id_peca, nome, categoria, estado, quantidade, preco):
    dados = {
        "id": id_peca,
        "nome": nome,
        "categoria": categoria,
        "estado": estado,
        "quantidade": int(quantidade),
        "preco": float(preco.replace(",", ".")),
    }
    return enviar("atualizar_peca", dados)


def excluir_peca(id_peca):
    dados = {"id": id_peca}
    return enviar("excluir_peca", dados)