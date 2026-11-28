
from datetime import date

class Encomenda:

    def __init__(
        self,
        id_cliente: int,
        data_pedido: date,
        data_pagamento: date,
        data_retirada: date,
        descricao: str
    ):

        if id_cliente is None:
            raise ValueError("A encomenda precisa de um cliente.")

        self.id_encomenda = None
        self.id_cliente = id_cliente
        self.data_pedido = data_pedido
        self.data_pagamento = data_pagamento
        self.data_retirada = data_retirada
        self.descricao = descricao

    def __str__(self):
        return (
            f"Encomenda(id_encomenda={self.id_encomenda}, "
            f"id_cliente={self.id_cliente}, "
            f"data_pedido={self.data_pedido}, "
            f"data_pagamento={self.data_pagamento}, "
            f"data_retirada={self.data_retirada}, "
            f"descricao={self.descricao})"
        )

    def __repr__(self):
        return self.__str__()

    # CREATE - Inserir encomenda
    def inserir_encomenda(self, conexao):
        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute("""
                INSERT INTO encomenda
                (id_cliente, data_pedido, data_pagamento,
                 data_retirada, descricao)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING id_encomenda
            """, (
                self.id_cliente,
                self.data_pedido,
                self.data_pagamento,
                self.data_retirada,
                self.descricao
            ))

            self.id_encomenda = cursor.fetchone()[0]
            conexao.commit()

            print("Encomenda cadastrada com sucesso!")
            return self

        except Exception as erro:
            conexao.rollback()
            print(f"Erro ao inserir encomenda: {erro}")
            return None

        finally:
            if cursor:
                cursor.close()

    # READ - Listar encomendas
    @staticmethod
    def listar_encomendas(conexao):
        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute("""
                SELECT id_encomenda, id_cliente, data_pedido,
                       data_pagamento, data_retirada, descricao
                FROM encomenda
                ORDER BY id_encomenda
            """)

            resultados = cursor.fetchall()
            encomendas = []

            for registro in resultados:
                encomenda = Encomenda(
                    id_cliente=registro[1],
                    data_pedido=registro[2],
                    data_pagamento=registro[3],
                    data_retirada=registro[4],
                    descricao=registro[5]
                )

                encomenda.id_encomenda = registro[0]
                encomendas.append(encomenda)

            return encomendas

        except Exception as erro:
            print(f"Erro ao listar encomendas: {erro}")
            return []

        finally:
            if cursor:
                cursor.close()

    # READ - Consultar encomenda
    @staticmethod
    def consultar_encomenda(id_encomenda, conexao):
        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute("""
                SELECT id_encomenda, id_cliente, data_pedido,
                       data_pagamento, data_retirada, descricao
                FROM encomenda
                WHERE id_encomenda = %s
            """, (id_encomenda,))

            registro = cursor.fetchone()

            if registro:
                encomenda = Encomenda(
                    id_cliente=registro[1],
                    data_pedido=registro[2],
                    data_pagamento=registro[3],
                    data_retirada=registro[4],
                    descricao=registro[5]
                )

                encomenda.id_encomenda = registro[0]
                return encomenda

            return None

        except Exception as erro:
            print(f"Erro ao consultar encomenda: {erro}")
            return None

        finally:
            if cursor:
                cursor.close()

    # UPDATE - Atualizar encomenda
    def atualizar_encomenda(self, conexao):
        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute("""
                UPDATE encomenda
                SET id_cliente = %s,
                    data_pedido = %s,
                    data_pagamento = %s,
                    data_retirada = %s,
                    descricao = %s
                WHERE id_encomenda = %s
            """, (
                self.id_cliente,
                self.data_pedido,
                self.data_pagamento,
                self.data_retirada,
                self.descricao,
                self.id_encomenda
            ))

            atualizado = cursor.rowcount > 0
            conexao.commit()

            if atualizado:
                print("Encomenda atualizada com sucesso!")

            return atualizado

        except Exception as erro:
            conexao.rollback()
            print(f"Erro ao atualizar encomenda: {erro}")
            return False

        finally:
            if cursor:
                cursor.close()

    # DELETE - Excluir encomenda
    @staticmethod
    def excluir_encomenda(id_encomenda, conexao):
        cursor = None

        try:
            cursor = conexao.cursor()

            cursor.execute("""
                DELETE FROM encomenda
                WHERE id_encomenda = %s
            """, (id_encomenda,))

            excluida = cursor.rowcount > 0
            conexao.commit()

            if excluida:
                print("Encomenda excluída com sucesso!")

            return excluida

        except Exception as erro:
            conexao.rollback()
            print(f"Erro ao excluir encomenda: {erro}")
            return False

        finally:
            if cursor:
                cursor.close()
                