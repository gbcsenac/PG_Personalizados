# janela.py — janela principal do PG_Personalizados
import tkinter as tk
from interface.menu import criar_menu
from interface.estilo import aplicar_estilos

class JanelaPGPersonalizados(tk.Tk):

    def __init__(self, conexao):
        super().__init__()

        self.conexao = conexao

        self.title("PG Personalizados")
        self.geometry("800x600")

        # Aplica o padrão visual do sistema
        aplicar_estilos(self)

        # Cria as abas da interface
        criar_menu(self, self.conexao)


# Permite testar a interface sem conectar ao PostgreSQL.
if __name__ == "__main__":
    janela = JanelaPGPersonalizados(None)
    janela.mainloop()