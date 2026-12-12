import customtkinter as ctk
import comunicacao

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


def formatar_resposta(resposta):
    if not isinstance(resposta, dict):
        return str(resposta)

    if not resposta.get("ok"):
        return f"ERRO: {resposta.get('erro', 'Erro desconhecido')}"

    resultado = resposta.get("resultado")

    if isinstance(resultado, list):
        if not resultado:
            return "OK — Nenhum registro encontrado."
        linhas = [f"OK — {len(resultado)} registro(s) encontrado(s):\n"]
        for item in resultado:
            detalhes = " | ".join(f"{chave}: {valor}" for chave, valor in item.items())
            linhas.append(f"• {detalhes}\n")
        return "\n".join(linhas).strip()

    if isinstance(resultado, dict):
        linhas = ["OK — Operação concluída:\n"]
        for chave, valor in resultado.items():
            linhas.append(f"• {chave}: {valor}")
        return "\n".join(linhas)

    return f"OK — {resultado}"


def escrever_saida(texto):
    caixa_saida.delete("1.0", "end")
    caixa_saida.insert("end", texto + "\n\n")
    caixa_saida.see("end")


def ao_clicar_conectar():
    ip = entrada_ip.get().strip() or "127.0.0.1"
    porta_texto = entrada_porta.get().strip() or "5000"

    try:
        porta = int(porta_texto)
    except ValueError:
        escrever_saida("Porta inválida. Digite um número, ex: 5000.")
        return

    ok, mensagem = comunicacao.conectar(ip, porta)
    escrever_saida(mensagem)


def ao_clicar_listar():
    aba_atual = abas.get()
    if aba_atual == "Clientes":
        id_cli = ent_cli_id.get().strip()
        resposta = comunicacao.listar_clientes(id_cli)
        escrever_saida(formatar_resposta(resposta))
        return
    if aba_atual == "Técnicos":
        id_tec = ent_tec_id.get().strip()
        resposta = comunicacao.listar_tecnicos(id_tec)
        escrever_saida(formatar_resposta(resposta))
        return
    if aba_atual == "Peças":
        id_pec = ent_pec_id.get().strip()
        resposta = comunicacao.listar_pecas(id_pec)
        escrever_saida(formatar_resposta(resposta))
        return
    escrever_saida(f"Enviando pedido: listar ({aba_atual})...")


def ao_clicar_cadastrar():
    aba_atual = abas.get()
    if aba_atual == "Clientes":
        nome = ent_cli_nome.get().strip()
        cpf = ent_cli_cpf.get().strip()
        telefone = ent_cli_tel.get().strip()
        if not nome or not cpf or not telefone:
            escrever_saida("Preencha Nome, CPF e Telefone para cadastrar o cliente.")
            return
        resposta = comunicacao.cadastrar_cliente(nome, cpf, telefone)
        escrever_saida(formatar_resposta(resposta))
        return
    if aba_atual == "Técnicos":
        nome = ent_tec_nome.get().strip()
        cpf = ent_tec_cpf.get().strip()
        telefone = ent_tec_tel.get().strip()
        if not nome or not cpf or not telefone:
            escrever_saida("Preencha Nome, CPF e Telefone para cadastrar o técnico.")
            return
        resposta = comunicacao.cadastrar_tecnico(nome, cpf, telefone)
        escrever_saida(formatar_resposta(resposta))
        return
    if aba_atual == "Peças":
        nome = ent_pec_nome.get().strip()
        categoria = ent_pec_categoria.get().strip()
        estado = ent_pec_estado.get().strip()
        quantidade = ent_pec_qtd.get().strip()
        preco = ent_pec_preco.get().strip()
        if not nome or not categoria or not estado or not quantidade or not preco:
            escrever_saida("Preencha Peça, Categoria, Estado, Quantidade e Preço para cadastrar.")
            return
        resposta = comunicacao.cadastrar_peca(nome, categoria, estado, quantidade, preco)
        escrever_saida(formatar_resposta(resposta))
        return
    escrever_saida(f"Enviando pedido: cadastrar em {aba_atual}...")


def ao_clicar_atualizar():
    aba_atual = abas.get()
    if aba_atual == "Clientes":
        id_cli = ent_cli_id.get().strip()
        nome = ent_cli_nome.get().strip()
        cpf = ent_cli_cpf.get().strip()
        telefone = ent_cli_tel.get().strip()
        if not id_cli or not nome or not cpf or not telefone:
            escrever_saida("Preencha ID, Nome, CPF e Telefone para atualizar o cliente.")
            return
        resposta = comunicacao.atualizar_cliente(id_cli, nome, cpf, telefone)
        escrever_saida(formatar_resposta(resposta))
        return
    if aba_atual == "Técnicos":
        id_tec = ent_tec_id.get().strip()
        nome = ent_tec_nome.get().strip()
        cpf = ent_tec_cpf.get().strip()
        telefone = ent_tec_tel.get().strip()
        if not id_tec or not nome or not cpf or not telefone:
            escrever_saida("Preencha ID, Nome, CPF e Telefone para atualizar o técnico.")
            return
        resposta = comunicacao.atualizar_tecnico(id_tec, nome, cpf, telefone)
        escrever_saida(formatar_resposta(resposta))
        return
    if aba_atual == "Peças":
        id_pec = ent_pec_id.get().strip()
        nome = ent_pec_nome.get().strip()
        categoria = ent_pec_categoria.get().strip()
        estado = ent_pec_estado.get().strip()
        quantidade = ent_pec_qtd.get().strip()
        preco = ent_pec_preco.get().strip()
        if not id_pec or not nome or not categoria or not estado or not quantidade or not preco:
            escrever_saida("Preencha ID, Peça, Categoria, Estado, Quantidade e Preço para atualizar.")
            return
        resposta = comunicacao.atualizar_peca(id_pec, nome, categoria, estado, quantidade, preco)
        escrever_saida(formatar_resposta(resposta))
        return
    escrever_saida(f"Enviando pedido: atualizar em {aba_atual}...")


def ao_clicar_excluir():
    aba_atual = abas.get()
    if aba_atual == "Clientes":
        id_cli = ent_cli_id.get().strip()
        if not id_cli:
            escrever_saida("Informe o ID do cliente para excluir.")
            return
        resposta = comunicacao.excluir_cliente(id_cli)
        escrever_saida(formatar_resposta(resposta))
        return
    if aba_atual == "Técnicos":
        id_tec = ent_tec_id.get().strip()
        if not id_tec:
            escrever_saida("Informe o ID do técnico para excluir.")
            return
        resposta = comunicacao.excluir_tecnico(id_tec)
        escrever_saida(formatar_resposta(resposta))
        return
    if aba_atual == "Peças":
        id_pec = ent_pec_id.get().strip()
        if not id_pec:
            escrever_saida("Informe o ID da peça para excluir.")
            return
        resposta = comunicacao.excluir_peca(id_pec)
        escrever_saida(formatar_resposta(resposta))
        return
    escrever_saida(f"Enviando pedido: excluir em {aba_atual}...")


janela = ctk.CTk()
janela.title("Clientes - Sistema Cliente-Servidor")
janela.geometry("700x700")

frame_conexao = ctk.CTkFrame(janela)
frame_conexao.pack(fill="x", padx=12, pady=(12, 6))

ctk.CTkLabel(frame_conexao, text="IP:").pack(side="left", padx=(10, 4), pady=10)
entrada_ip = ctk.CTkEntry(frame_conexao, width=150, placeholder_text="127.0.0.1")
entrada_ip.pack(side="left", padx=4, pady=10)

ctk.CTkLabel(frame_conexao, text="Porta:").pack(side="left", padx=(10, 4), pady=10)
entrada_porta = ctk.CTkEntry(frame_conexao, width=80, placeholder_text="5000")
entrada_porta.pack(side="left", padx=4, pady=10)

btn_conectar = ctk.CTkButton(frame_conexao, text="Conectar", command=ao_clicar_conectar)
btn_conectar.pack(side="left", padx=12, pady=10)

abas = ctk.CTkTabview(janela, height=285)
abas.pack(fill="x", padx=12, pady=6)

aba_clientes = abas.add("Clientes")
aba_tecnicos = abas.add("Técnicos")
aba_pecas = abas.add("Peças")

aba_clientes.grid_columnconfigure(1, weight=1)

ctk.CTkLabel(aba_clientes, text="ID:").grid(row=0, column=0, sticky="e", padx=10, pady=4)
ent_cli_id = ctk.CTkEntry(aba_clientes, placeholder_text="Automático no cadastro (use para Listar ID/Atualizar/Excluir)")
ent_cli_id.grid(row=0, column=1, sticky="ew", padx=(0, 10), pady=4)

ctk.CTkLabel(aba_clientes, text="Nome:").grid(row=1, column=0, sticky="e", padx=10, pady=4)
ent_cli_nome = ctk.CTkEntry(aba_clientes, placeholder_text="Nome do cliente")
ent_cli_nome.grid(row=1, column=1, sticky="ew", padx=(0, 10), pady=4)

ctk.CTkLabel(aba_clientes, text="CPF:").grid(row=2, column=0, sticky="e", padx=10, pady=4)
ent_cli_cpf = ctk.CTkEntry(aba_clientes, placeholder_text="000.000.000-00")
ent_cli_cpf.grid(row=2, column=1, sticky="ew", padx=(0, 10), pady=4)

ctk.CTkLabel(aba_clientes, text="Telefone:").grid(row=3, column=0, sticky="e", padx=10, pady=4)
ent_cli_tel = ctk.CTkEntry(aba_clientes, placeholder_text="(00) 00000-0000")
ent_cli_tel.grid(row=3, column=1, sticky="ew", padx=(0, 10), pady=4)

aba_tecnicos.grid_columnconfigure(1, weight=1)

ctk.CTkLabel(aba_tecnicos, text="ID:").grid(row=0, column=0, sticky="e", padx=10, pady=4)
ent_tec_id = ctk.CTkEntry(aba_tecnicos, placeholder_text="Automático no cadastro (use para Listar ID/Atualizar/Excluir)")
ent_tec_id.grid(row=0, column=1, sticky="ew", padx=(0, 10), pady=4)

ctk.CTkLabel(aba_tecnicos, text="Nome:").grid(row=1, column=0, sticky="e", padx=10, pady=4)
ent_tec_nome = ctk.CTkEntry(aba_tecnicos, placeholder_text="Nome do técnico")
ent_tec_nome.grid(row=1, column=1, sticky="ew", padx=(0, 10), pady=4)

ctk.CTkLabel(aba_tecnicos, text="CPF:").grid(row=2, column=0, sticky="e", padx=10, pady=4)
ent_tec_cpf = ctk.CTkEntry(aba_tecnicos, placeholder_text="000.000.000-00")
ent_tec_cpf.grid(row=2, column=1, sticky="ew", padx=(0, 10), pady=4)

ctk.CTkLabel(aba_tecnicos, text="Telefone:").grid(row=3, column=0, sticky="e", padx=10, pady=4)
ent_tec_tel = ctk.CTkEntry(aba_tecnicos, placeholder_text="(00) 00000-0000")
ent_tec_tel.grid(row=3, column=1, sticky="ew", padx=(0, 10), pady=4)

aba_pecas.grid_columnconfigure(1, weight=1)

ctk.CTkLabel(aba_pecas, text="ID:").grid(row=0, column=0, sticky="e", padx=10, pady=4)
ent_pec_id = ctk.CTkEntry(aba_pecas, placeholder_text="Automático no cadastro (use para Listar ID/Atualizar/Excluir)")
ent_pec_id.grid(row=0, column=1, sticky="ew", padx=(0, 10), pady=4)

ctk.CTkLabel(aba_pecas, text="Peça:").grid(row=1, column=0, sticky="e", padx=10, pady=4)
ent_pec_nome = ctk.CTkEntry(aba_pecas, placeholder_text="Nome da peça")
ent_pec_nome.grid(row=1, column=1, sticky="ew", padx=(0, 10), pady=4)

ctk.CTkLabel(aba_pecas, text="Categoria:").grid(row=2, column=0, sticky="e", padx=10, pady=4)
ent_pec_categoria = ctk.CTkEntry(aba_pecas, placeholder_text="Categoria")
ent_pec_categoria.grid(row=2, column=1, sticky="ew", padx=(0, 10), pady=4)

ctk.CTkLabel(aba_pecas, text="Estado:").grid(row=3, column=0, sticky="e", padx=10, pady=4)
ent_pec_estado = ctk.CTkEntry(aba_pecas, placeholder_text="Novo / Usado")
ent_pec_estado.grid(row=3, column=1, sticky="ew", padx=(0, 10), pady=4)

ctk.CTkLabel(aba_pecas, text="Quantidade:").grid(row=4, column=0, sticky="e", padx=10, pady=4)
ent_pec_qtd = ctk.CTkEntry(aba_pecas, placeholder_text="0")
ent_pec_qtd.grid(row=4, column=1, sticky="ew", padx=(0, 10), pady=4)

ctk.CTkLabel(aba_pecas, text="Preço:").grid(row=5, column=0, sticky="e", padx=10, pady=4)
ent_pec_preco = ctk.CTkEntry(aba_pecas, placeholder_text="0.00")
ent_pec_preco.grid(row=5, column=1, sticky="ew", padx=(0, 10), pady=4)

frame_botoes = ctk.CTkFrame(janela)
frame_botoes.pack(fill="x", padx=12, pady=6)

ctk.CTkButton(frame_botoes, text="Listar", command=ao_clicar_listar).pack(side="left", expand=True, padx=5, pady=10)
ctk.CTkButton(frame_botoes, text="Cadastrar", command=ao_clicar_cadastrar).pack(side="left", expand=True, padx=5, pady=10)
ctk.CTkButton(frame_botoes, text="Atualizar", command=ao_clicar_atualizar).pack(side="left", expand=True, padx=5, pady=10)
ctk.CTkButton(frame_botoes, text="Excluir", command=ao_clicar_excluir, fg_color="#a83232", hover_color="#802222").pack(side="left", expand=True, padx=5, pady=10)

caixa_saida = ctk.CTkTextbox(janela)
caixa_saida.pack(fill="both", expand=True, padx=12, pady=(6, 12))

janela.mainloop()