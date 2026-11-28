# menu.py — organiza as abas do sistema PG_Personalizados.
from tkinter import ttk

from interface.aba_clientes import criar_aba_clientes
from interface.aba_produtos import criar_aba_produtos
from interface.aba_encomendas import criar_aba_encomendas
from interface.aba_itens_encomenda import criar_aba_itens_encomenda

def criar_menu(janela, conexao):

    menu = ttk.Notebook(janela)

    # Aba Clientes
    aba_clientes = ttk.Frame(menu)
    criar_aba_clientes(aba_clientes, conexao)
    menu.add(aba_clientes, text="Clientes")

    # Aba Produtos
    aba_produtos = ttk.Frame(menu)
    criar_aba_produtos(aba_produtos, conexao)
    menu.add(aba_produtos, text="Produtos")

    # Aba Encomendas
    aba_encomendas = ttk.Frame(menu)
    criar_aba_encomendas(aba_encomendas, conexao)
    menu.add(aba_encomendas, text="Encomendas")

    # Aba Itens da Encomenda
    aba_itens_encomenda = ttk.Frame(menu)
    criar_aba_itens_encomenda(aba_itens_encomenda, conexao)
    menu.add(aba_itens_encomenda, text="Itens da Encomenda")

    menu.pack(expand=True, fill="both")