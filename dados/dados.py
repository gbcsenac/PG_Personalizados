# dados.py
# Camada de acesso ao banco de dados PostgreSQL.

from cliente import Cliente
from crud_produto import Produto
from encomenda import Encomenda
from item_encomenda import ItemEncomenda

class Dados:

    def __init__(self, conexao):
        self.conexao = conexao

    # ======================================
    # MÉTODOS AUXILIARES
    # ======================================

    def _executar_comando(self, sql, valores=(), retornar_id=False):
        cursor = None

        try:
            cursor = self.conexao.cursor()
            cursor.execute(sql, valores)

            if retornar_id:
                registro = cursor.fetchone()

                if registro is None:
                    raise RuntimeError("O banco não retornou o ID.")

                resultado = registro[0]
            else:
                resultado = cursor.rowcount

            self.conexao.commit()
            return resultado

        except Exception:
            self.conexao.rollback()
            raise

        finally:
            if cursor:
                cursor.close()

    def _consultar_todos(self, sql, valores=()):
        cursor = None

        try:
            cursor = self.conexao.cursor()
            cursor.execute(sql, valores)

            return cursor.fetchall()

        except Exception:
            self.conexao.rollback()
            raise

        finally:
            if cursor:
                cursor.close()

    def _consultar_um(self, sql, valores=()):
        cursor = None

        try:
            cursor = self.conexao.cursor()
            cursor.execute(sql, valores)

            return cursor.fetchone()

        except Exception:
            self.conexao.rollback()
            raise

        finally:
            if cursor:
                cursor.close()

    # ======================================
    # CRUD DE CLIENTES
    # ======================================

    def inserir_cliente(self, cliente):

        id_cliente = self._executar_comando("""
            INSERT INTO cliente
            (nome, telefone, email, tipo)
            VALUES (%s, %s, %s, %s)
            RETURNING id_cliente
        """, (
            cliente.nome,
            cliente.telefone,
            cliente.email,
            cliente.tipo
        ), retornar_id=True)

        cliente.id_cliente = id_cliente
        return cliente

    def listar_clientes(self):

        registros = self._consultar_todos("""
            SELECT id_cliente, nome, telefone, email, tipo
            FROM cliente
            ORDER BY id_cliente
        """)

        return [
            Cliente(
                nome=r[1],
                telefone=r[2],
                email=r[3],
                tipo=r[4],
                id_cliente=r[0]
            )
            for r in registros
        ]

    def atualizar_cliente(self, cliente):

        return self._executar_comando("""
            UPDATE cliente
            SET nome = %s,
                telefone = %s,
                email = %s,
                tipo = %s
            WHERE id_cliente = %s
        """, (
            cliente.nome,
            cliente.telefone,
            cliente.email,
            cliente.tipo,
            cliente.id_cliente
        )) > 0

    def excluir_cliente(self, id_cliente):

        return self._executar_comando("""
            DELETE FROM cliente
            WHERE id_cliente = %s
        """, (id_cliente,)) > 0

    # ======================================
    # CRUD DE PRODUTOS
    # ======================================

    def inserir_produto(self, produto):

        id_produto = self._executar_comando("""
            INSERT INTO produto
            (nome, tipo, preco, quantidade_disponivel)
            VALUES (%s, %s, %s, %s)
            RETURNING id_produto
        """, (
            produto.nome,
            produto.tipo,
            produto.preco,
            produto.quantidade_disponivel
        ), retornar_id=True)

        produto.id_produto = id_produto
        return produto

    def listar_produtos(self):

        registros = self._consultar_todos("""
            SELECT id_produto, nome, tipo, preco,
                   quantidade_disponivel
            FROM produto
            ORDER BY id_produto
        """)

        produtos = []

        for r in registros:
            produto = Produto(
                nome=r[1],
                tipo=r[2],
                preco=r[3],
                quantidade_disponivel=r[4]
            )

            produto.id_produto = r[0]
            produtos.append(produto)

        return produtos

    def atualizar_produto(self, produto):

        return self._executar_comando("""
            UPDATE produto
            SET nome = %s,
                tipo = %s,
                preco = %s,
                quantidade_disponivel = %s
            WHERE id_produto = %s
        """, (
            produto.nome,
            produto.tipo,
            produto.preco,
            produto.quantidade_disponivel,
            produto.id_produto
        )) > 0

    def excluir_produto(self, id_produto):

        return self._executar_comando("""
            DELETE FROM produto
            WHERE id_produto = %s
        """, (id_produto,)) > 0

    # ======================================
    # CRUD DE ENCOMENDAS
    # ======================================

    def inserir_encomenda(self, encomenda):

        id_encomenda = self._executar_comando("""
            INSERT INTO encomenda
            (id_cliente, data_pedido, data_pagamento,
             data_retirada, descricao)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id_encomenda
        """, (
            encomenda.id_cliente,
            encomenda.data_pedido,
            encomenda.data_pagamento,
            encomenda.data_retirada,
            encomenda.descricao
        ), retornar_id=True)

        encomenda.id_encomenda = id_encomenda
        return encomenda

    def listar_encomendas(self):

        registros = self._consultar_todos("""
            SELECT id_encomenda, id_cliente, data_pedido,
                   data_pagamento, data_retirada, descricao
            FROM encomenda
            ORDER BY id_encomenda
        """)

        encomendas = []

        for r in registros:
            encomenda = Encomenda(
                id_cliente=r[1],
                data_pedido=r[2],
                data_pagamento=r[3],
                data_retirada=r[4],
                descricao=r[5]
            )

            encomenda.id_encomenda = r[0]
            encomendas.append(encomenda)

        return encomendas

    def consultar_encomenda(self, id_encomenda):

        r = self._consultar_um("""
            SELECT id_encomenda, id_cliente, data_pedido,
                   data_pagamento, data_retirada, descricao
            FROM encomenda
            WHERE id_encomenda = %s
        """, (id_encomenda,))

        if not r:
            return None

        encomenda = Encomenda(
            id_cliente=r[1],
            data_pedido=r[2],
            data_pagamento=r[3],
            data_retirada=r[4],
            descricao=r[5]
        )

        encomenda.id_encomenda = r[0]
        return encomenda

    def atualizar_encomenda(self, encomenda):

        return self._executar_comando("""
            UPDATE encomenda
            SET id_cliente = %s,
                data_pedido = %s,
                data_pagamento = %s,
                data_retirada = %s,
                descricao = %s
            WHERE id_encomenda = %s
        """, (
            encomenda.id_cliente,
            encomenda.data_pedido,
            encomenda.data_pagamento,
            encomenda.data_retirada,
            encomenda.descricao,
            encomenda.id_encomenda
        )) > 0

    def excluir_encomenda(self, id_encomenda):

        return self._executar_comando("""
            DELETE FROM encomenda
            WHERE id_encomenda = %s
        """, (id_encomenda,)) > 0

    # ======================================
    # CRUD DE ITENS DA ENCOMENDA
    # ======================================

    def inserir_item(self, item):

        self._executar_comando("""
            INSERT INTO item_encomenda
            (id_produto, id_encomenda, quantidade, preco)
            VALUES (%s, %s, %s, %s)
        """, (
            item.id_produto,
            item.id_encomenda,
            item.quantidade,
            item.preco
        ))

        return item

    def listar_itens(self):

        registros = self._consultar_todos("""
            SELECT id_produto, id_encomenda, quantidade, preco
            FROM item_encomenda
            ORDER BY id_encomenda, id_produto
        """)

        return [
            ItemEncomenda(*r)
            for r in registros
        ]

    def consultar_item(self, id_produto, id_encomenda):

        r = self._consultar_um("""
            SELECT id_produto, id_encomenda, quantidade, preco
            FROM item_encomenda
            WHERE id_produto = %s
              AND id_encomenda = %s
        """, (id_produto, id_encomenda))

        if not r:
            return None

        return ItemEncomenda(*r)

    def atualizar_item(self, item):

        return self._executar_comando("""
            UPDATE item_encomenda
            SET quantidade = %s,
                preco = %s
            WHERE id_produto = %s
              AND id_encomenda = %s
        """, (
            item.quantidade,
            item.preco,
            item.id_produto,
            item.id_encomenda
        )) > 0

    def excluir_item(self, id_produto, id_encomenda):

        return self._executar_comando("""
            DELETE FROM item_encomenda
            WHERE id_produto = %s
              AND id_encomenda = %s
        """, (
            id_produto,
            id_encomenda
        )) > 0
