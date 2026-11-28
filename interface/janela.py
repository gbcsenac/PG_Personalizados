# janela.py — janela principal do PG_Personalizados
import tkinter as tk
from interface.menu import criar_menu

class JanelaPGPersonalizados(tk.Tk):

    def __init__(self, conexao):
        super().__init__()

        self.conexao = conexao

        self.title("PG Personalizados")
        self.geometry("800x600")

        criar_menu(self, self.conexao)


# Permite testar a interface sem conectar ao PostgreSQL.
if __name__ == "__main__":
    janela = JanelaPGPersonalizados(None)
    janela.mainloop()