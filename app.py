import streamlit as st
import pandas as pd
from servicos.vendas import cadastrar_venda
from repositorio.vendas import listar_vendas
from dados.database import criar_tabela

criar_tabela()

st.set_page_config(
    page_title="Projeto Colheita",
    page_icon="💰",
    layout="wide"
)
st.title("Painel de vendas")

produto = st.text_input("Produto")
custo = st.number_input("Valor de custo")
venda = st.number_input("Valor de venda")
pagamento = st.selectbox("Forma de pagamento", ["PIX", "CRÉDITO", "DÉBITO", "DINHEIRO"])

if st.button("Registrar venda"):
    cadastrar_venda(produto, custo, venda, pagamento)
    st.success("Venda registrada com sucesso!")

vendas = listar_vendas()

lucro_total = sum(v[4] for v in vendas)


st.subheader("Lucro total até o momento")
st.write(f"R$ {lucro_total}")

colunas = ["ID", "NOME", "VALOR DE CUSTO", "VALOR DE VENDA", "LUCRO", "FORMA DE PAGAMENTO", "DATA DA VENDA"]
dataFrame = pd.DataFrame(vendas, columns=colunas)
st.subheader("Últimas vendas")
st.dataframe(dataFrame)

