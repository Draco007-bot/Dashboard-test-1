import streamlit as st
import pandas as pd
import plotly.express as px 

st.set_page_config(
    page_title="Dashboard lojinha da vanda",
    page_icon="",
    layout="wide"
)
st.title("Lojinha da Vanda")
df = pd.read_csv ("dados.csv")
df ["data"] = pd.to_datetime(df["data"])
st.sidebar .header ('filtro')
categorias = st.sidebar .multiselect(
    "categoria",
    options=df["categoria"].unique(),
    default=df["categoria"].unique()
)
df_filtrado = df[df["categoria"].isin(categorias)]
total_vendas = df_filtrado["vendas"].sum()
media_vendas = df_filtrado["vendas"].mean()
col1, col2 = st.columns(2)
with col1:
    st.metric("Total de Vendas", f"R$  {total_vendas:,.2f}")

with col2:
    st.metric("Media de vendas",f"R$ {media_vendas:,.2f}")
linha_xd = px.line(
    df_filtrado,
    x = "data",
    y = "vendas",
     title = "evulução das vendas"
    )
st.plotly_chart(linha_xd, use_container_width=True)

categoria_vendas =(
    df_filtrado
    .groupby("categoria")["vendas"]
    .sum()
    .reset_index()
)
barras_xd = px.bar(
    categoria_vendas,
    x = "categoria",
    y = "vendas",
    title ="vendas por categoria"
)
st.plotly_chart(barras_xd, use_container_width=True)
st.subheader ("Dados")
st.dataframe (df_filtrado)