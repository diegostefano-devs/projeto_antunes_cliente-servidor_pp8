import json
import socket

sock = None
leitor = None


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