
class ItemEncomenda:

    def __init__(
        self,
        id_produto: int,
        id_encomenda: int,
        quantidade: int,
        preco: float
    ):
        self.id_produto = id_produto
        self.id_encomenda = id_encomenda
        self.quantidade = quantidade
        self.preco = preco

    def __str__(self):
        return (
            f"ItemEncomenda(id_produto={self.id_produto}, "
            f"id_encomenda={self.id_encomenda}, "
            f"quantidade={self.quantidade}, "
            f"preco={self.preco})"
        )

    def __repr__(self):
        return self.__str__()

    # CREATE - Inserir item
    def inserir_item(self, conexao):
        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute("""
                INSERT INTO item_encomenda
                (id_produto, id_encomenda, quantidade, preco)
                VALUES (%s, %s, %s, %s)
            """, (
                self.id_produto,
                self.id_encomenda,
                self.quantidade,
                self.preco
            ))

            conexao.commit()
            print("Item da encomenda cadastrado com sucesso!")
            return self

        except Exception as erro:
            conexao.rollback()
            print(f"Erro ao inserir item: {erro}")
            return None

        finally:
            if cursor:
                cursor.close()

    # READ - Listar itens
    @staticmethod
    def listar_itens(conexao):
        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute("""
                SELECT id_produto, id_encomenda, quantidade, preco
                FROM item_encomenda
                ORDER BY id_encomenda, id_produto
            """)

            resultados = cursor.fetchall()

            return [
                ItemEncomenda(*registro)
                for registro in resultados
            ]

        except Exception as erro:
            print(f"Erro ao listar itens: {erro}")
            return []

        finally:
            if cursor:
                cursor.close()

    # READ - Consultar item
    @staticmethod
    def consultar_item(id_produto, id_encomenda, conexao):
        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute("""
                SELECT id_produto, id_encomenda, quantidade, preco
                FROM item_encomenda
                WHERE id_produto = %s
                AND id_encomenda = %s
            """, (id_produto, id_encomenda))

            registro = cursor.fetchone()

            if registro:
                return ItemEncomenda(*registro)

            return None

        except Exception as erro:
            print(f"Erro ao consultar item: {erro}")
            return None

        finally:
            if cursor:
                cursor.close()

    # UPDATE - Atualizar item
    def atualizar_item(self, conexao):
        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute("""
                UPDATE item_encomenda
                SET quantidade = %s,
                    preco = %s
                WHERE id_produto = %s
                AND id_encomenda = %s
            """, (
                self.quantidade,
                self.preco,
                self.id_produto,
                self.id_encomenda
            ))

            atualizado = cursor.rowcount > 0
            conexao.commit()

            if atualizado:
                print("Item atualizado com sucesso!")

            return atualizado

        except Exception as erro:
            conexao.rollback()
            print(f"Erro ao atualizar item: {erro}")
            return False

        finally:
            if cursor:
                cursor.close()

    # DELETE - Excluir item
    @staticmethod
    def excluir_item(id_produto, id_encomenda, conexao):
        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute("""
                DELETE FROM item_encomenda
                WHERE id_produto = %s
                AND id_encomenda = %s
            """, (id_produto, id_encomenda))

            excluido = cursor.rowcount > 0
            conexao.commit()

            if excluido:
                print("Item excluído com sucesso!")

            return excluido

        except Exception as erro:
            conexao.rollback()
            print(f"Erro ao excluir item: {erro}")
            return False

        finally:
            if cursor:
                cursor.close()