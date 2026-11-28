# main.py — ponto de entrada do sistema PG_Personalizados
# Abre a conexão com o PostgreSQL, inicia a janela
# e fecha a conexão quando o sistema é encerrado.

from conexao import conectar
from interface.janela import JanelaPGPersonalizados
def main():
    conexao = conectar()

    try:
        janela = JanelaPGPersonalizados(conexao)
        janela.mainloop()

    finally:
        conexao.close()


if __name__ == "__main__":
    main()