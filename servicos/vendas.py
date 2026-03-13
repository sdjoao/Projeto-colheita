from modelagem.vendas import Venda
from repositorio.vendas import salvar_venda
from datetime import datetime

def cadastrar_venda(produto, custo, precoVenda, pagamento):
    data = datetime.now().strftime("%d/%m/%Y")

    venda = Venda(produto, custo, precoVenda, pagamento, data)
    salvar_venda(venda)



