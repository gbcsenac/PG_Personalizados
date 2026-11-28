# aba_produtos.py — formulário de cadastro de produtos.
from tkinter import ttk, messagebox
from crud_produto import Produto

def criar_aba_produtos(aba, conexao):

    titulo = ttk.Label(
        aba,
        text="Cadastro de Produtos",
        font=("Arial", 16, "bold")
    )
    titulo.pack(pady=20)

    formulario = ttk.Frame(aba)
    formulario.pack(padx=20, pady=10)

    # Nome
    ttk.Label(formulario, text="Nome:").grid(
        row=0, column=0, sticky="w", pady=5
    )
    entrada_nome = ttk.Entry(formulario, width=40)
    entrada_nome.grid(row=0, column=1, pady=5)

    # Tipo
    ttk.Label(formulario, text="Tipo:").grid(
        row=1, column=0, sticky="w", pady=5
    )
    entrada_tipo = ttk.Combobox(
        formulario,
        values=("caneca", "camiseta"),
        state="readonly",
        width=37
    )
    entrada_tipo.grid(row=1, column=1, pady=5)

    # Preço
    ttk.Label(formulario, text="Preço:").grid(
        row=2, column=0, sticky="w", pady=5
    )
    entrada_preco = ttk.Entry(formulario, width=40)
    entrada_preco.grid(row=2, column=1, pady=5)

    # Quantidade disponível
    ttk.Label(formulario, text="Quantidade disponível:").grid(
        row=3, column=0, sticky="w", pady=5
    )
    entrada_quantidade = ttk.Entry(formulario, width=40)
    entrada_quantidade.grid(row=3, column=1, pady=5)

    # Função para cadastrar produto
    def cadastrar(event=None):

        if conexao is None:
            messagebox.showwarning(
                "Atenção",
                "Execute o sistema pelo main.py para cadastrar produtos."
            )
            return

        nome = entrada_nome.get().strip()
        tipo = entrada_tipo.get()
        preco_texto = entrada_preco.get().strip().replace(",", ".")
        quantidade_texto = entrada_quantidade.get().strip()

        # Validar campos obrigatórios
        if not nome or not tipo or not preco_texto or not quantidade_texto:
            messagebox.showwarning(
                "Atenção",
                "Preencha todos os campos."
            )
            return

        # Converter os valores
        try:
            preco = float(preco_texto)
            quantidade = int(quantidade_texto)

            if preco <= 0:
                raise ValueError("O preço deve ser maior que zero.")

            if quantidade < 0:
                raise ValueError("A quantidade não pode ser negativa.")

        except ValueError as erro:
            messagebox.showwarning(
                "Dados inválidos",
                str(erro)
            )
            return

        # Criar objeto Produto
        produto = Produto(
            nome=nome,
            tipo=tipo,
            preco=preco,
            quantidade_disponivel=quantidade
        )

        # Inserir no PostgreSQL
        produto_cadastrado = produto.inserir_produto(conexao)

        if produto_cadastrado is not None:

            messagebox.showinfo(
                "Sucesso",
                f"Produto cadastrado!\nID: {produto.id_produto}"
            )

            # Limpar os campos
            entrada_nome.delete(0, "end")
            entrada_tipo.set("")
            entrada_preco.delete(0, "end")
            entrada_quantidade.delete(0, "end")

            entrada_nome.focus()

        else:
            messagebox.showerror(
                "Erro",
                "Não foi possível cadastrar o produto. "
                "Verifique o terminal para consultar o erro."
            )

    # Botão Cadastrar
    botao_cadastrar = ttk.Button(
        aba,
        text="Cadastrar",
        command=cadastrar
    )
    botao_cadastrar.pack(pady=15)

    # Permitir cadastro com a tecla Enter
    entrada_nome.bind("<Return>", cadastrar)
    entrada_tipo.bind("<Return>", cadastrar)
    entrada_preco.bind("<Return>", cadastrar)
    entrada_quantidade.bind("<Return>", cadastrar)
