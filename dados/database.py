import sqlite3

def conectar():
    conectar = sqlite3.connect("vendas.db")
    return conectar

def criar_tabela():
    conector = conectar()
    executor = conector.cursor()

    executor.execute("""
    CREATE TABLE IF NOT EXISTS vendas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produto TEXT,
    custo REAL,
    preco_venda REAL,
    lucro REAL,
    pagamento TEXT,
    data_venda TEXT)""")

    conector.commit()
    conector.close()