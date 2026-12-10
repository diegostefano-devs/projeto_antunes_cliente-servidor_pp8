import socket


IP = "0.0.0.0"          
PORTA = 5000
PEDIDO = '{"acao": "listar_cliente"}'      

s = socket.create_connection((IP, PORTA))
s.sendall((PEDIDO + "\n").encode("utf-8"))
print("RESPOSTA:", s.makefile(encoding="utf-8").readline().strip())
s.close()