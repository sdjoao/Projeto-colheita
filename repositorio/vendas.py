from dados.database import conectar

def salvar_venda(venda):
    conector = conectar()
    executor = conector.cursor()

    executor.execute("""
    INSERT INTO vendas (produto, custo, preco_venda, lucro, pagamento, data_venda)
    VALUES (?,?,?,?,?,?)
                     """,(
    str(venda.produto),float(venda.custo), float(venda.precoVenda), float(venda.lucro), str(venda.pagamento), str(venda.dataVenda)))

    conector.commit()
    conector.close()

def listar_vendas():
    conector = conectar()
    executor = conector.cursor()

    executor.execute("SELECT * FROM vendas")

    vendas = executor.fetchall()

    conector.close()

    return vendas