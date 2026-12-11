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

ctk.CTkLabel(janela, text="Mensagens e registros:", anchor="w").pack(fill="x", padx=14, pady=(12, 2))
caixa_saida = ctk.CTkTextbox(janela, height=220)
caixa_saida.pack(fill="both", expand=True, padx=12, pady=(0, 12))

janela.mainloop()