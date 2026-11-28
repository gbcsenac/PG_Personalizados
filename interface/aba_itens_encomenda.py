import tkinter as tk
from tkinter import ttk, messagebox

from item_encomenda import ItemEncomenda


def criar_aba_itens_encomenda(aba, conexao):

    # Título
    titulo = ttk.Label(
        aba,
        text="Cadastro de Itens da Encomenda",
        font=("Arial", 16, "bold")
    )
    titulo.pack(pady=15)

    # Formulário
    formulario = ttk.Frame(aba)
    formulario.pack(pady=10)

    ttk.Label(formulario, text="ID da Encomenda:").grid(
        row=0, column=0, padx=5, pady=5, sticky="w"
    )
    entrada_encomenda = ttk.Entry(formulario, width=30)
    entrada_encomenda.grid(row=0, column=1, padx=5, pady=5)

    ttk.Label(formulario, text="ID do Produto:").grid(
        row=1, column=0, padx=5, pady=5, sticky="w"
    )
    entrada_produto = ttk.Entry(formulario, width=30)
    entrada_produto.grid(row=1, column=1, padx=5, pady=5)

    ttk.Label(formulario, text="Quantidade:").grid(
        row=2, column=0, padx=5, pady=5, sticky="w"
    )
    entrada_quantidade = ttk.Entry(formulario, width=30)
    entrada_quantidade.grid(row=2, column=1, padx=5, pady=5)

    ttk.Label(formulario, text="Preço:").grid(
        row=3, column=0, padx=5, pady=5, sticky="w"
    )
    entrada_preco = ttk.Entry(formulario, width=30)
    entrada_preco.grid(row=3, column=1, padx=5, pady=5)

    # Tabela
    colunas = (
        "id_encomenda",
        "id_produto",
        "quantidade",
        "preco"
    )

    tabela = ttk.Treeview(
        aba,
        columns=colunas,
        show="headings",
        height=10
    )

    tabela.heading("id_encomenda", text="ID Encomenda")
    tabela.heading("id_produto", text="ID Produto")
    tabela.heading("quantidade", text="Quantidade")
    tabela.heading("preco", text="Preço")

    tabela.pack(fill="both", expand=True, padx=15, pady=10)

    # Listar itens
    def carregar_itens():

        for item in tabela.get_children():
            tabela.delete(item)

        itens = ItemEncomenda.listar_itens(conexao)

        for item in itens:
            tabela.insert(
                "",
                "end",
                values=(
                    item.id_encomenda,
                    item.id_produto,
                    item.quantidade,
                    item.preco
                )
            )

    # Cadastrar item
    def cadastrar_item():

        try:
            id_encomenda = int(entrada_encomenda.get())
            id_produto = int(entrada_produto.get())
            quantidade = int(entrada_quantidade.get())
            preco = float(entrada_preco.get().replace(",", "."))

            if quantidade <= 0:
                messagebox.showwarning(
                    "Atenção",
                    "A quantidade deve ser maior que zero."
                )
                return

            if preco <= 0:
                messagebox.showwarning(
                    "Atenção",
                    "O preço deve ser maior que zero."
                )
                return

            item = ItemEncomenda(
                id_produto=id_produto,
                id_encomenda=id_encomenda,
                quantidade=quantidade,
                preco=preco
            )

            resultado = item.inserir_item(conexao)

            if resultado:
                messagebox.showinfo(
                    "Sucesso",
                    "Item cadastrado na encomenda!"
                )

                entrada_encomenda.delete(0, tk.END)
                entrada_produto.delete(0, tk.END)
                entrada_quantidade.delete(0, tk.END)
                entrada_preco.delete(0, tk.END)

                carregar_itens()

            else:
                messagebox.showerror(
                    "Erro",
                    "Não foi possível cadastrar o item."
                )

        except ValueError:
            messagebox.showerror(
                "Erro",
                "Preencha os campos com números válidos."
            )

        except Exception as erro:
            messagebox.showerror(
                "Erro",
                f"Erro ao cadastrar item: {erro}"
            )

    # Botões
    botoes = ttk.Frame(aba)
    botoes.pack(pady=10)

    ttk.Button(
        botoes,
        text="Cadastrar Item",
        command=cadastrar_item
    ).pack(side="left", padx=5)

    ttk.Button(
        botoes,
        text="Atualizar Lista",
        command=carregar_itens
    ).pack(side="left", padx=5)

    carregar_itens()
