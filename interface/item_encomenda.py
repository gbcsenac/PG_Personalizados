
import psycopg2 as pg

class ItemEncomenda:

    def __init__(self, id_produto, id_encomenda, quantidade, preco):
        self.id_produto = id_produto
        self.id_encomenda = id_encomenda
        self.quantidade = quantidade
        self.preco = preco

    def __str__(self):
        return (
            f"Produto: {self.id_produto} | "
            f"Encomenda: {self.id_encomenda} | "
            f"Quantidade: {self.quantidade} | "
            f"Preço: R$ {self.preco}"
        )

    __repr__ = __str__

    # CREATE - Inserir item na encomenda
    @staticmethod
    def inserir_item(conexao, item):
        try:
            with conexao.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO item_encomenda
                    (id_produto, id_encomenda, quantidade, preco)
                    VALUES (%s, %s, %s, %s)
                """, (
                    item.id_produto,
                    item.id_encomenda,
                    item.quantidade,
                    item.preco
                ))

            conexao.commit()
            return True

        except pg.Error:
            conexao.rollback()
            raise

    # READ - Listar todos os itens
    @staticmethod
    def listar_itens(conexao):
        with conexao.cursor() as cursor:
            cursor.execute("""
                SELECT id_produto, id_encomenda, quantidade, preco
                FROM item_encomenda
                ORDER BY id_encomenda, id_produto
            """)
            return cursor.fetchall()

    # READ - Consultar um item pela chave composta
    @staticmethod
    def consultar_item(conexao, id_produto, id_encomenda):
        with conexao.cursor() as cursor:
            cursor.execute("""
                SELECT id_produto, id_encomenda, quantidade, preco
                FROM item_encomenda
                WHERE id_produto = %s AND id_encomenda = %s
            """, (id_produto, id_encomenda))

            return cursor.fetchone()

    # UPDATE - Atualizar quantidade e preço
    @staticmethod
    def atualizar_item(conexao, id_produto, id_encomenda, quantidade, preco):
        try:
            with conexao.cursor() as cursor:
                cursor.execute("""
                    UPDATE item_encomenda
                    SET quantidade = %s, preco = %s
                    WHERE id_produto = %s AND id_encomenda = %s
                """, (quantidade, preco, id_produto, id_encomenda))

                atualizado = cursor.rowcount > 0

            conexao.commit()
            return atualizado

        except pg.Error:
            conexao.rollback()
            raise

    # DELETE - Excluir item da encomenda
    @staticmethod
    def excluir_item(conexao, id_produto, id_encomenda):
        try:
            with conexao.cursor() as cursor:
                cursor.execute("""
                    DELETE FROM item_encomenda
                    WHERE id_produto = %s AND id_encomenda = %s
                """, (id_produto, id_encomenda))

                excluido = cursor.rowcount > 0

            conexao.commit()
            return excluido

        except pg.Error:
            conexao.rollback()
            raise