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