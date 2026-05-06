# 🥃 Dashboard de Cachaças Brasileiras

Este projeto foi desenvolvido como parte do Sprint 5 da TripleTen.

O objetivo do projeto é criar um aplicativo web interativo utilizando Streamlit, pandas e Plotly Express para análise de dados.

---

## 📊 Sobre o projeto

Os dados utilizados no projeto foram baseados nas 50 cachaças finalistas do VII Ranking da Cúpula da Cachaça 2026.

As informações de nome, região, categoria e notas foram extraídas do ranking oficial.

Como o ranking não disponibiliza valores de mercado, os preços foram adicionados ao dataset a partir de duas abordagens:

- Para as 25 cachaças com maior pontuação no ranking, foram realizadas buscas em lojas especializadas, sites oficiais e marketplaces, utilizando valores médios de mercado;
- Para as demais cachaças, foram utilizados preços estimados com base em categoria, posicionamento de mercado e padrões observados nas cachaças com preço real coletado.

O dataset também inclui uma coluna chamada `preco_real`, indicando se o valor foi obtido diretamente do mercado (`sim`) ou estimado (`nao`).

---

## 🔍 Funcionalidades do aplicativo

O aplicativo permite:

- Visualizar a distribuição das notas das cachaças;
- Analisar a relação entre preço e avaliação;
- Comparar preços por categoria;
- Avaliar a média de notas por categoria;
- Filtrar os dados por:
  - Região
  - Categoria
  - Tipo de madeira

---

## 💡 Principais insights

A análise mostra que a qualidade das cachaças não está diretamente relacionada ao preço.

Embora produtos premium apresentem valores mais elevados, existem diversas opções mais acessíveis com avaliações semelhantes, reforçando a importância de considerar o custo-benefício, além de características como categoria, madeira de envelhecimento e região de origem.

---

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- Plotly Express
- Streamlit

---

## 📁 Estrutura do projeto

```text
.
├── README.md
├── app.py
├── cachaca.csv
├── requirements.txt
├── notebooks
│   └── EDA.ipynb
└── .streamlit
    └── config.toml

    ---

## 🚀 Link do aplicativo

https://dashboard-cachacas.onrender.com