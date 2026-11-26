
# dados_peewee.py
# Acesso ao PostgreSQL utilizando Peewee.
# Versão alternativa ao acesso com SQL manual.
# O sistema utiliza as mesmas tabelas do criar_tabelas.sql.

from peewee import (
    AutoField,
    CharField,
    DateField,
    DecimalField,
    ForeignKeyField,
    IntegerField,
    TextField,
    Model,
    PostgresqlDatabase,
    DatabaseProxy,
    CompositeKey,
)


# ---------- conexão ----------

banco = DatabaseProxy()


def conectar_peewee():
    """Inicializa a conexão do Peewee com o PostgreSQL."""

    conexao = PostgresqlDatabase(
        "pavane_greyce",
        host="localhost",
        user="postgres",
        password="SUA_SENHA_LOCAL",
        port=5432,
    )

    banco.initialize(conexao)

    return conexao


# ---------- classe base ----------

class Base(Model):

    class Meta:
        database = banco


# ---------- tabela cliente ----------

class Cliente(Base):

    id_cliente = AutoField()
    nome = CharField(max_length=100)
    telefone = CharField(max_length=20, unique=True)
    email = CharField(max_length=120, null=True, unique=True)
    tipo = CharField(max_length=50, null=True)

    class Meta:
        table_name = "cliente"


# ---------- tabela produto ----------

class Produto(Base):

    id_produto = AutoField()
    nome = CharField(max_length=100)
    tipo = CharField(max_length=20)
    preco = DecimalField(max_digits=10, decimal_places=2)
    quantidade_disponivel = IntegerField(null=True)

    class Meta:
        table_name = "produto"


# ---------- tabela encomenda ----------

class Encomenda(Base):

    id_encomenda = AutoField()

    cliente = ForeignKeyField(
        Cliente,
        column_name="id_cliente"
    )

    data_pedido = DateField(null=True)
    data_pagamento = DateField(null=True)
    data_retirada = DateField(null=True)
    descricao = TextField(null=True)

    class Meta:
        table_name = "encomenda"


# ---------- tabela item_encomenda ----------

class ItemEncomenda(Base):

    produto = ForeignKeyField(
        Produto,
        column_name="id_produto"
    )

    encomenda = ForeignKeyField(
        Encomenda,
        column_name="id_encomenda"
    )

    quantidade = IntegerField()
    preco = DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        table_name = "item_encomenda"
        primary_key = CompositeKey("produto", "encomenda")



if __name__ == "__main__":

    from uuid import uuid4

    conexao = conectar_peewee()

    try:
        conexao.connect()

        print("Conexão via Peewee realizada!")

        # 1. CREATE - CADASTRAR
        telefone_teste = f"TESTE{uuid4().hex[:12]}"

        cliente = Cliente.create(
            nome="Cliente Teste Peewee",
            telefone=telefone_teste,
            email=None,
            tipo="teste"
        )

        print("\nCREATE - Cliente cadastrado:")
        print(cliente.nome)

        # 2. READ - CONSULTAR
        consulta = Cliente.get_by_id(cliente.id_cliente)

        print("\nREAD - Cliente consultado:")
        print(consulta.nome)

        # 3. UPDATE - ATUALIZAR
        Cliente.update(
            nome="Cliente Atualizado Peewee"
        ).where(
            Cliente.id_cliente == cliente.id_cliente
        ).execute()

        atualizado = Cliente.get_by_id(cliente.id_cliente)

        print("\nUPDATE - Cliente atualizado:")
        print(atualizado.nome)

        # 4. DELETE - EXCLUIR
        atualizado.delete_instance()

        print("\nDELETE - Cliente excluído!")

    finally:
        conexao.close()

# TESTE CRUD - PEEWEE

# CREATE -> create()          -> INSERT
# READ   -> get_by_id()       -> SELECT
# UPDATE -> update()          -> UPDATE
# DELETE -> delete_instance() -> DELETE

# RESULTADO:
# 4 operações executadas com sucesso.
# Cliente cadastrado, consultado,
# atualizado e excluído.