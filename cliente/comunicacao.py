import json
import socket

sock = None
leitor = None

def conectar(ip="127.0.0.1", porta=5000, timeout=5.0):
    global sock, leitor
    fechar()
    novo_sock = socket.create_connection((ip, int(porta)), timeout=timeout)
    sock = novo_sock
    leitor = sock.makefile("r", encoding="utf-8")
    return True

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