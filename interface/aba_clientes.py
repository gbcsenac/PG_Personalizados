# aba_clientes.py — formulário de cadastro de clientes.
from tkinter import ttk, messagebox
from cliente import Cliente, RepositorioCliente

def criar_aba_clientes(aba, conexao):
  
    repositorio = (
        RepositorioCliente(conexao)
        if conexao is not None
        else None
    )

    titulo = ttk.Label(
        aba,
        text="Cadastro de Clientes",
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

    # Telefone
    ttk.Label(formulario, text="Telefone:").grid(
        row=1, column=0, sticky="w", pady=5
    )
    entrada_telefone = ttk.Entry(formulario, width=40)
    entrada_telefone.grid(row=1, column=1, pady=5)

    # E-mail
    ttk.Label(formulario, text="E-mail:").grid(
        row=2, column=0, sticky="w", pady=5
    )
    entrada_email = ttk.Entry(formulario, width=40)
    entrada_email.grid(row=2, column=1, pady=5)

    # Tipo
    ttk.Label(formulario, text="Tipo:").grid(
        row=3, column=0, sticky="w", pady=5
    )
    entrada_tipo = ttk.Entry(formulario, width=40)
    entrada_tipo.grid(row=3, column=1, pady=5)

    # Função para cadastrar cliente
    def cadastrar(event=None):

        if repositorio is None:
            messagebox.showwarning(
                "Atenção",
                "Execute o sistema pelo main.py para cadastrar clientes."
            )
            return

        nome = entrada_nome.get().strip()
        telefone = entrada_telefone.get().strip()
        email = entrada_email.get().strip()
        tipo = entrada_tipo.get().strip()

        # Validação dos campos obrigatórios
        if not nome or not telefone:
            messagebox.showwarning(
                "Atenção",
                "Preencha os campos Nome e Telefone."
            )
            return

        cliente = Cliente(
            nome=nome,
            telefone=telefone,
            email=email or None,
            tipo=tipo or None
        )

        try:
            cliente_cadastrado = repositorio.inserir_cliente(cliente)

            messagebox.showinfo(
                "Sucesso",
                f"Cliente cadastrado!\nID: {cliente_cadastrado.id_cliente}"
            )

            # Limpa os campos após o cadastro
            entrada_nome.delete(0, "end")
            entrada_telefone.delete(0, "end")
            entrada_email.delete(0, "end")
            entrada_tipo.delete(0, "end")

            entrada_nome.focus()

        except Exception as erro:
            conexao.rollback()

            messagebox.showerror(
                "Erro no cadastro",
                f"Não foi possível cadastrar o cliente:\n{erro}"
            )

    # Botão Cadastrar
    botao_cadastrar = ttk.Button(
        aba,
        text="Cadastrar",
        command=cadastrar
    )
    botao_cadastrar.pack(pady=15)

    # Permite cadastrar pressionando Enter nos campos
    entrada_nome.bind("<Return>", cadastrar)
    entrada_telefone.bind("<Return>", cadastrar)
    entrada_email.bind("<Return>", cadastrar)
    entrada_tipo.bind("<Return>", cadastrar)
