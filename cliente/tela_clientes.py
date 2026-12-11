import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


def escrever_saida(texto):
    caixa_saida.delete("1.0", "end")
    caixa_saida.insert("end", texto + "\n")
    caixa_saida.see("end")

def ao_clicar_conectar():
    ip = entrada_ip.get()
    porta = entrada_porta.get()
    escrever_saida(f"Tentando conectar em {ip}:{porta}...")

def ao_clicar_listar():
    escrever_saida("Enviando pedido: listar...")

def ao_clicar_cadastrar():
    cliente = entrada_cliente.get()
    escrever_saida(f"Enviando pedido: cadastrar {cliente}...")

def ao_clicar_atualizar():
    id_reg = entrada_id.get()
    escrever_saida(f"Enviando pedido: atualizar ID {id_reg}...")

def ao_clicar_excluir():
    id_reg = entrada_id.get()
    escrever_saida(f"Enviando pedido: excluir ID {id_reg}...")    

janela = ctk.CTk()
janela.title("Clientes - Sistema Cliente-Servidor")
janela.geometry("700x520")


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


frame_dados = ctk.CTkFrame(janela)
frame_dados.pack(fill="x", padx=12, pady=6)
frame_dados.grid_columnconfigure(1, weight=1) 

ctk.CTkLabel(frame_dados, text="ID:").grid(row=0, column=0, sticky="e", padx=10, pady=5)
entrada_id = ctk.CTkEntry(frame_dados, placeholder_text="Apenas para Atualizar/Excluir")
entrada_id.grid(row=0, column=1, sticky="ew", padx=(0, 10), pady=5)

ctk.CTkLabel(frame_dados, text="Cliente:").grid(row=1, column=0, sticky="e", padx=10, pady=5)
entrada_cliente = ctk.CTkEntry(frame_dados, placeholder_text="Nome do cliente")
entrada_cliente.grid(row=1, column=1, sticky="ew", padx=(0, 10), pady=5)

ctk.CTkLabel(frame_dados, text="Serviço:").grid(row=2, column=0, sticky="e", padx=10, pady=5)
entrada_servico = ctk.CTkEntry(frame_dados, placeholder_text="Ex: Troca de tela")
entrada_servico.grid(row=2, column=1, sticky="ew", padx=(0, 10), pady=5)

ctk.CTkLabel(frame_dados, text="Data:").grid(row=3, column=0, sticky="e", padx=10, pady=5)
entrada_data = ctk.CTkEntry(frame_dados, placeholder_text="DD/MM")
entrada_data.grid(row=3, column=1, sticky="ew", padx=(0, 10), pady=5)

ctk.CTkLabel(frame_dados, text="Hora:").grid(row=4, column=0, sticky="e", padx=10, pady=5)
entrada_hora = ctk.CTkEntry(frame_dados, placeholder_text="HH:MM")
entrada_hora.grid(row=4, column=1, sticky="ew", padx=(0, 10), pady=5)


frame_botoes = ctk.CTkFrame(janela, fg_color="transparent")
frame_botoes.pack(fill="x", padx=12, pady=6)

btn_listar = ctk.CTkButton(frame_botoes, text="Listar", command=ao_clicar_listar)
btn_listar.pack(side="left", padx=(0, 6), expand=True, fill="x")

btn_cadastrar = ctk.CTkButton(frame_botoes, text="Cadastrar", command=ao_clicar_cadastrar)
btn_cadastrar.pack(side="left", padx=6, expand=True, fill="x")

btn_atualizar = ctk.CTkButton(frame_botoes, text="Atualizar", command=ao_clicar_atualizar)
btn_atualizar.pack(side="left", padx=6, expand=True, fill="x")

btn_excluir = ctk.CTkButton(frame_botoes, text="Excluir", fg_color="#D9534F", hover_color="#C9302C", command=ao_clicar_excluir)
btn_excluir.pack(side="left", padx=(6, 0), expand=True, fill="x")


ctk.CTkLabel(janela, text="Mensagens e registros:", anchor="w").pack(fill="x", padx=14, pady=(12, 2))
caixa_saida = ctk.CTkTextbox(janela, height=220)
caixa_saida.pack(fill="both", expand=True, padx=12, pady=(0, 12))

janela.mainloop()