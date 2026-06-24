import mysql.connector
from mysql.connector import Error

def conectar_banco():
    """Estabelecer Conexão"""

    try: #tentar conectar
        conexao = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "root",
            database = "produto",
        )
        if conexao.is_connected():
            print("conectou!")
            return conexao
    except Error as erro : 
        print(f"Erro ao conectar : {erro}")
        return None


def cadastrar_produto():
    """Inserir novos produtos na Entrada"""
    conexao_aberta = conectar_banco()

    if conexao_aberta:
        cursor = conexao_aberta.cursor()
        data_entrada = input("Data da Entrada do Produto:")
        cod_produto = input("Insira o Código do Produto : ")
        sql = "INSERT INTO entrada (data_entrada , cod_produto) VALUES(%s,%s)"
        dados = (data_entrada, cod_produto)
    try: 
        cursor.execute(sql,dados)
        conexao_aberta.commit()
        print(f"{data_entrada} cadastrado com sucesso!")
    except Error as erro : 
        print(f"Erro ao cadastrar : {erro}")
    finally:
        cursor.close()
        conexao_aberta.close()
cadastrar_produto()


def produtos_table():
    """Inserir novos produtos na produtos_table"""
    conexao_aberta = conectar_banco()

    if conexao_aberta:
        cursor = conexao_aberta.cursor()
        nome_produto = input("Nome do produto : ")
        categoria = input("Categoria do produto : ")
        quantidade = input("Quantidade : ")
        valor_unitario = input( "valor do produto : ")
        sql = "INSERT INTO produtos_table (nome_produto , categoria , quantidade , valor_unitario) VALUES(%s,%s,%s,%s,%s)"
        dados = (nome_produto , categoria , quantidade , valor_unitario,)

    try: 
        cursor.execute(sql,dados)
        conexao_aberta.commit()
        print(f"{nome_produto} cadastrado com sucesso!")
    except Error as erro : 
        print(f"Erro ao cadastrar : {erro}")
    finally:
        cursor.close()
        conexao_aberta.close()
produtos_table()

def vw_estoque():
    """buscar valor final na saída"""
    conexao_aberta = conectar_banco()

    if conexao_aberta:
        sql = "SELECT * FROM produtos_table"
        valor_final = quantidade * valor_unitário
        cursor = conexao_aberta.cursor()
        data_final = input("Qual será a data final : ")
        sql = "INSERT INTO vw_estoque (valor_final,) VALUES(%s,%s)"
        dados = (valor_final, data_final)
        print(f"O valor final será {valor_final} R$")
    try: 
        cursor.execute(sql,dados)
        conexao_aberta.commit()
        print(f" data final cadastrada com sucesso!")
    except Error as erro : 
        print(f"Erro ao cadastrar : {erro}")
    finally:
        cursor.close()
        conexao_aberta.close()
vw_estoque()

