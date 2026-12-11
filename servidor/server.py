import json
import socket
import clientes 
import tecnicos
import pecas

HOST = "0.0.0.0"
PORTA = 5000

def iniciar_servidor():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((HOST, PORTA))
        servidor.listen()
        print(f"Servidor escutando em {HOST}:{PORTA}")

        while True:
            conexao, endereco = servidor.accept()
            print(f"Conectado por {endereco}")
            with conexao:
                leitura = conexao.makefile("r", encoding="utf-8")
                escrita = conexao.makefile("w", encoding="utf-8")
                for linha in leitura:
                    linha = linha.strip()
                    if not linha:
                        continue
                    print(f"Pedido recebido de {endereco[0]}: {linha}")
                    try:
                        requisicao = json.loads(linha)
                        resposta = processar_requisicao(requisicao)
                    except json.JSONDecodeError:
                        resposta = {"ok": False, "erro": "JSON inválido"}
                    escrita.write(json.dumps(resposta, ensure_ascii=False) + "\n")
                    escrita.flush()

def processar_requisicao(requisicao: dict) -> dict:
    if not isinstance(requisicao, dict):
        return{"ok": False, "erro": "O pedido precisa ser um objeto JSON."}
    
    acao = requisicao.get("acao")
    dados = requisicao.get("dados") or {}
    try:
        if acao == "cadastrar_cliente":
            novo_id = clientes.cadastrar(
                dados["cpf"], dados["nome"], dados["telefone"]
            )
            return {"ok": True, "resultado": {"id": novo_id}}

        if acao == "listar_cliente":
            return {"ok": True, "resultado": clientes.listar()}

        if acao == "atualizar_cliente":
            linhas = clientes.atualizar(
                dados["id"], dados["cpf"], dados["nome"], dados["telefone"]
            )
            return {"ok": True, "resultado": {"linhas_atualizadas": linhas}}

        if acao == "excluir_cliente":
            linhas = clientes.excluir(dados["id"])
            return {"ok": True, "resultado": {"linhas_excluidas": linhas}}

        if acao == "cadastrar_tecnico":
            novo_id = tecnicos.cadastrar(
                dados["cpf"], dados["nome"], dados["telefone"]
            )
            return {"ok": True, "resultado": {"id": novo_id}}

        if acao == "listar_tecnicos":
            return {"ok": True, "resultado": tecnicos.listar()}

        if acao == "atualizar_tecnico":
            linhas = tecnicos.atualizar(
                dados["id"], dados["cpf"], dados["nome"], dados["telefone"]
            )
            return {"ok": True, "resultado": {"linhas_atualizadas": linhas}}

        if acao == "excluir_tecnico":
            linhas = tecnicos.excluir(dados["id"])
            return {"ok": True, "resultado": {"linhas_excluidas": linhas}}

        if acao == "cadastrar_peca":
            novo_id = pecas.cadastrar(
                dados["nome"],
                dados["categoria"],
                dados["quantidade"],
                dados["estado"],
                dados["preco"],
            )
            return {"ok": True, "resultado": {"id" : novo_id}}

        if acao == "listar_pecas":
            return {"ok": True, "resultado": pecas.listar()}

        if acao == "atualizar_peca":
            linhas = pecas.atualizar(
                dados["id"],
                dados["nome"],
                dados["categoria"],
                dados["quantidade"],
                dados["estado"],
                dados["preco"],
            )
            return {"ok": True, "resultado": {"linhas_atualizadas": linhas}}

        if acao == "excluir_peca":
            linhas = pecas.excluir(dados["id"])
            return {"ok" : True, "resultado" : {"linhas_excluidas" : linhas}}

        return {"ok": False, "erro": f"Ação desconhecida: {acao}"}

    except KeyError as erro:
        return {"ok": False, "erro": f"Campo obrigatório!: {erro}"}
    except ValueError as erro:
        return {"ok": False, "erro": str(erro)}
    except Exception as erro:
        return {"ok": False, "erro": f"Erro interno no servidor: {erro}"}

if __name__ == "__main__":
    iniciar_servidor()