import socket

IP = "127.0.0.1"         
PORTA = 5000

PEDIDOS = [
    '{"acao": "listar_cliente"}',
    '5',
    '"oi"',
    '[1, 2]',
    'null',
    '{"acao": "listar_cliente"}',   
]

s = socket.create_connection((IP, PORTA))
leitor = s.makefile(encoding="utf-8")

for pedido in PEDIDOS:
    s.sendall((pedido + "\n").encode("utf-8"))
    print("PEDIDO  :", pedido)
    print("RESPOSTA:", leitor.readline().strip())
    print()

s.close()