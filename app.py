import pandas as pd
import plotly.express as px
import streamlit as st

# ---------------------------
# CONFIGURAÇÃO DA PÁGINA
# ---------------------------
st.set_page_config(
    page_title="Dashboard de Cachaças Brasileiras",
    layout="wide"
)

# ---------------------------
# PERSONALIZAÇÃO VISUAL
# ---------------------------
st.markdown(
    """
    <style>
    section[data-testid="stSidebar"] {
        background-color: #111111;
    }

    section[data-testid="stSidebar"] * {
        color: white !important;
    }

    .stMultiSelect [data-baseweb="tag"] {
        background-color: #D9A441 !important;
        color: white !important;
        border-radius: 8px !important;
    }

    .stMultiSelect [data-baseweb="tag"] span {
        color: white !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------------------
# CARREGAR DADOS
# ---------------------------
df = pd.read_csv("cachaca.csv")

# Ajustar nomes das regiões
mapa_regioes = {
    "S": "Sul",
    "SE": "Sudeste",
    "NE": "Nordeste",
    "CO": "Centro-Oeste"
}

df["regiao"] = df["regiao"].replace(mapa_regioes)

# ---------------------------
# TÍTULO E INTRODUÇÃO
# ---------------------------
st.title("🥃 Dashboard de Cachaças Brasileiras")

st.write("""
Este aplicativo apresenta uma análise exploratória das 50 cachaças finalistas do
VII Ranking da Cúpula da Cachaça 2026.

Use os filtros laterais para explorar os dados por região, categoria e tipo de madeira.
""")

# ---------------------------
# FILTROS
# ---------------------------
st.sidebar.header("Filtros")

regiao = st.sidebar.multiselect(
    "Região",
    options=sorted(df["regiao"].dropna().unique()),
    default=sorted(df["regiao"].dropna().unique())
)

categoria = st.sidebar.multiselect(
    "Categoria",
    options=sorted(df["categoria"].dropna().unique()),
    default=sorted(df["categoria"].dropna().unique())
)

madeira = st.sidebar.multiselect(
    "Madeira",
    options=sorted(df["madeira"].dropna().unique()),
    default=sorted(df["madeira"].dropna().unique())
)

mostrar_tabela = st.sidebar.checkbox(
    "Mostrar relação das cachaças",
    value=True
)

# Aplicar filtros
df_filtrado = df[
    (df["regiao"].isin(regiao)) &
    (df["categoria"].isin(categoria)) &
    (df["madeira"].isin(madeira))
]

# ---------------------------
# MÉTRICAS INICIAIS
# ---------------------------
st.subheader("📌 Visão geral dos dados")

col1, col2, col3 = st.columns(3)

col1.metric("Cachaças exibidas", len(df_filtrado))

if len(df_filtrado) > 0:
    col2.metric("Maior nota", round(df_filtrado["nota"].max(), 2))
    col3.metric("Preço médio", f"R$ {df_filtrado['preco'].mean():.2f}")
else:
    col2.metric("Maior nota", "-")
    col3.metric("Preço médio", "-")

# Se nenhum dado for encontrado após os filtros
if len(df_filtrado) == 0:
    st.warning("Nenhuma cachaça encontrada com os filtros selecionados.")
else:

    # ---------------------------
    # HISTOGRAMA DAS NOTAS
    # ---------------------------
    st.subheader("📊 Distribuição das notas")

    fig_hist = px.histogram(
        df_filtrado,
        x="nota",
        nbins=15,
        title="Distribuição das notas das cachaças finalistas",
        labels={"nota": "Nota"}
    )

    st.plotly_chart(fig_hist, use_container_width=True)

    st.write("""
    **Conclusão do histograma:**  
    A maior parte das cachaças finalistas está concentrada em faixas de notas mais altas.
    Isso mostra que o ranking reúne produtos com bom nível de qualidade, mesmo entre
    diferentes categorias, regiões e tipos de madeira.
    """)

    # ---------------------------
    # GRÁFICO DE DISPERSÃO: PREÇO X NOTA
    # ---------------------------
    st.subheader("💰 Relação entre preço e nota")

    fig_scatter = px.scatter(
        df_filtrado,
        x="preco",
        y="nota",
        color="categoria",
        hover_data=["nome", "uf", "regiao", "madeira"],
        title="Relação entre preço e nota",
        labels={
            "preco": "Preço estimado / coletado (R$)",
            "nota": "Nota",
            "categoria": "Categoria"
        }
    )

    st.plotly_chart(fig_scatter, use_container_width=True)

    st.write("""
    **Conclusão do gráfico de dispersão:**  
    A análise mostra que preço alto não garante, necessariamente, uma nota mais alta.
    Algumas cachaças com preços mais acessíveis aparecem com avaliações próximas às
    cachaças de maior valor, indicando oportunidades de melhor custo-benefício.
    """)

    # ---------------------------
    # BOXPLOT: PREÇO POR CATEGORIA
    # ---------------------------
    st.subheader("📦 Preço por categoria")

    fig_box = px.box(
        df_filtrado,
        x="categoria",
        y="preco",
        color="categoria",
        title="Distribuição de preços por categoria",
        labels={
            "categoria": "Categoria",
            "preco": "Preço estimado / coletado (R$)"
        }
    )

    st.plotly_chart(fig_box, use_container_width=True)

    st.write("""
    **Conclusão do boxplot:**  
    As categorias relacionadas ao envelhecimento em madeira, especialmente madeira
    estrangeira e blends, apresentam maior variação de preços. Mesmo assim, essa
    variação não significa que todas as cachaças mais caras terão as melhores notas.
    """)

    # ---------------------------
    # GRÁFICO EXTRA: MÉDIA DE NOTA POR CATEGORIA
    # ---------------------------
    st.subheader("🏆 Média de nota por categoria")

    media_categoria = (
        df_filtrado
        .groupby("categoria", as_index=False)["nota"]
        .mean()
        .sort_values("nota", ascending=False)
    )

    fig_bar = px.bar(
        media_categoria,
        x="categoria",
        y="nota",
        title="Média de nota por categoria",
        labels={
            "categoria": "Categoria",
            "nota": "Média da nota"
        }
    )

    st.plotly_chart(fig_bar, use_container_width=True)

    st.write("""
    **Conclusão do gráfico de barras:**  
    A comparação das médias por categoria ajuda a observar quais grupos apresentam
    melhor desempenho geral no ranking. Essa análise complementa a avaliação de preço,
    pois mostra que a qualidade pode estar distribuída em diferentes estilos de produção.
    """)

    # ---------------------------
    # TABELA COM AS CACHAÇAS
    # ---------------------------
    if mostrar_tabela:
        st.subheader("📋 Relação das cachaças analisadas")

        st.write(f"Total de cachaças exibidas após os filtros: **{len(df_filtrado)}**")

        st.dataframe(df_filtrado, use_container_width=True)

    # ---------------------------
    # CONCLUSÃO GERAL
    # ---------------------------
    st.subheader("📌 Conclusão geral")

    st.write("""
A análise evidencia que o mercado de cachaças brasileiras apresenta qualidade distribuída
entre diferentes faixas de preço.

Os resultados indicam que o valor mais alto não garante, necessariamente, uma melhor avaliação.
Existem cachaças mais acessíveis com desempenho semelhante às mais caras, o que reforça
a importância de avaliar antes da compra, o custo-benefício e considerar fatores como categoria,
tipo de madeira e origem na análise da qualidade.
""")