import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


def escrever_saida(texto):
    caixa_saida.delete("1.0", "end")
    caixa_saida.insert("end", texto + "\n")
    caixa_saida.see("end")


janela = ctk.CTk()
janela.title("Clientes - Sistema Cliente-Servidor")
janela.geometry("700x520")

ctk.CTkLabel(janela, text="Mensagens e registros:", anchor="w").pack(fill="x", padx=14, pady=(12, 2))
caixa_saida = ctk.CTkTextbox(janela, height=220)
caixa_saida.pack(fill="both", expand=True, padx=12, pady=(0, 12))


janela.mainloop()