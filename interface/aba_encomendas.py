import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from encomenda import Encomenda


def criar_aba_encomendas(aba, conexao):

    # Título
    titulo = ttk.Label(
        aba,
        text="Cadastro de Encomendas",
        font=("Arial", 16, "bold")
    )
    titulo.pack(pady=15)

    # Campos
    formulario = ttk.Frame(aba)
    formulario.pack(pady=10)

    ttk.Label(formulario, text="ID do Cliente:").grid(
        row=0, column=0, padx=5, pady=5, sticky="w"
    )
    entrada_cliente = ttk.Entry(formulario, width=30)
    entrada_cliente.grid(row=0, column=1, padx=5, pady=5)

    ttk.Label(formulario, text="Descrição:").grid(
        row=1, column=0, padx=5, pady=5, sticky="w"
    )
    entrada_descricao = ttk.Entry(formulario, width=30)
    entrada_descricao.grid(row=1, column=1, padx=5, pady=5)

    ttk.Label(formulario, text="Data do Pedido (AAAA-MM-DD):").grid(
        row=2, column=0, padx=5, pady=5, sticky="w"
    )
    entrada_data = ttk.Entry(formulario, width=30)
    entrada_data.grid(row=2, column=1, padx=5, pady=5)

    entrada_data.insert(0, str(date.today()))

    # Tabela
    colunas = (
        "id_encomenda",
        "id_cliente",
        "data_pedido",
        "descricao"
    )

    tabela = ttk.Treeview(
        aba,
        columns=colunas,
        show="headings",
        height=10
    )

    tabela.heading("id_encomenda", text="ID")
    tabela.heading("id_cliente", text="Cliente")
    tabela.heading("data_pedido", text="Data do Pedido")
    tabela.heading("descricao", text="Descrição")

    tabela.pack(fill="both", expand=True, padx=15, pady=10)

    # Listar encomendas
    def carregar_encomendas():

        for item in tabela.get_children():
            tabela.delete(item)

        encomendas = Encomenda.listar_encomendas(conexao)

        for encomenda in encomendas:
            tabela.insert(
                "",
                "end",
                values=(
                    encomenda.id_encomenda,
                    encomenda.id_cliente,
                    encomenda.data_pedido,
                    encomenda.descricao
                )
            )

    # Cadastrar encomenda
    def cadastrar_encomenda():

        try:
            id_cliente = int(entrada_cliente.get())
            descricao = entrada_descricao.get().strip()
            data_pedido = date.fromisoformat(
                entrada_data.get().strip()
            )

            if not descricao:
                messagebox.showwarning(
                    "Atenção",
                    "Informe a descrição da encomenda."
                )
                return

            encomenda = Encomenda(
                id_cliente=id_cliente,
                data_pedido=data_pedido,
                data_pagamento=None,
                data_retirada=None,
                descricao=descricao
            )

            resultado = encomenda.inserir_encomenda(conexao)

            if resultado:
                messagebox.showinfo(
                    "Sucesso",
                    "Encomenda cadastrada!"
                )

                entrada_cliente.delete(0, tk.END)
                entrada_descricao.delete(0, tk.END)
                entrada_data.delete(0, tk.END)
                entrada_data.insert(0, str(date.today()))

                carregar_encomendas()

            else:
                messagebox.showerror(
                    "Erro",
                    "Não foi possível cadastrar a encomenda."
                )

        except ValueError:
            messagebox.showerror(
                "Erro",
                "Informe um ID de cliente válido e uma data no formato AAAA-MM-DD."
            )

        except Exception as erro:
            messagebox.showerror(
                "Erro",
                f"Erro ao cadastrar: {erro}"
            )

    # Botões
    botoes = ttk.Frame(aba)
    botoes.pack(pady=10)

    ttk.Button(
        botoes,
        text="Cadastrar Encomenda",
        command=cadastrar_encomenda
    ).pack(side="left", padx=5)

    ttk.Button(
        botoes,
        text="Atualizar Lista",
        command=carregar_encomendas
    ).pack(side="left", padx=5)

    carregar_encomendas()
