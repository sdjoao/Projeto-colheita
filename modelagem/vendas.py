class Venda:
    def __init__(self, produto, custo, precoVenda, pagamento, dataVenda):
        self.produto = produto
        self.custo = custo
        self.precoVenda = precoVenda
        self.pagamento = pagamento
        self.dataVenda = dataVenda
        self.lucro = precoVenda - custo