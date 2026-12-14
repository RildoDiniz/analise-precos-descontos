"""Análise de Preços e Descontos — Projeto Semantix / Módulo 13 (EBAC).

> ⚠️ Dados fictícios de exemplo: a base ``data/precos_exemplo.csv`` foi
> gerada artificialmente (seed 42, 300 linhas) apenas para demonstrar esta
> análise. Não são dados reais de nenhuma loja ou empresa.

Pergunta de negócio: como variam preços e descontos por categoria e marca,
e onde o desconto médio é maior?

Como rodar:
    python -m venv .venv
    # Windows: .venv\\Scripts\\activate
    # Linux/macOS: source .venv/bin/activate
    pip install -r requirements.txt
    python analise_precos.py

Os gráficos são salvos em ``graficos/`` em PNG e SVG.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE = Path(__file__).resolve().parent
DADOS = BASE / "data" / "precos_exemplo.csv"
GRAFICOS = BASE / "graficos"
GRAFICOS.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


def salvar(fig, nome):
    """Salva a figura em PNG e SVG."""
    fig.savefig(GRAFICOS / f"{nome}.png", dpi=150, bbox_inches="tight")
    fig.savefig(GRAFICOS / f"{nome}.svg", bbox_inches="tight")
    plt.close(fig)


def main():
    # --- 1. Carregar dados ---
    df = pd.read_csv(DADOS)
    print("Dimensões da base:", df.shape)
    print(df.head())

    # --- 2. Média e mediana dos preços por categoria ---
    media_preco = df.groupby("Categoria")["Preco_Normal"].mean()
    mediana_preco = df.groupby("Categoria")["Preco_Normal"].median()
    comparacao = pd.DataFrame({"Média": media_preco, "Mediana": mediana_preco})
    comparacao["Diferença"] = comparacao["Média"] - comparacao["Mediana"]
    print("\nMédia e mediana de Preco_Normal por Categoria:\n", comparacao.round(2))
    print("\nCategorias com média acima da mediana:\n",
          comparacao[comparacao["Média"] > comparacao["Mediana"]])
    print("\nCategorias com média abaixo da mediana:\n",
          comparacao[comparacao["Média"] < comparacao["Mediana"]])

    # --- 3. Desvio padrão por categoria ---
    desvio_padrao = df.groupby("Categoria")["Preco_Normal"].std()
    categoria_maior_desvio = desvio_padrao.idxmax()
    print("\nDesvio padrão de Preco_Normal por Categoria:\n", desvio_padrao.round(2))
    print("Categoria com maior desvio padrão:",
          categoria_maior_desvio,
          f"(R$ {desvio_padrao.max():.2f})")

    # --- 4. Boxplot da categoria com maior desvio padrão ---
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.boxplot(
        y=df.loc[df["Categoria"] == categoria_maior_desvio, "Preco_Normal"], ax=ax
    )
    ax.set_title(f"Distribuição de Preco_Normal para {categoria_maior_desvio}")
    ax.set_ylabel("Preço Normal (R$)")
    salvar(fig, "boxplot_maior_desvio")

    # --- 5. Média de descontos por categoria ---
    media_desconto = df.groupby("Categoria")["Desconto"].mean()
    print("\nMédia de Desconto por Categoria:\n", media_desconto.round(4))
    print("Categoria com maior desconto médio:",
          media_desconto.idxmax(),
          f"({media_desconto.max():.1%})")

    fig, ax = plt.subplots(figsize=(12, 6))
    media_desconto.sort_values().plot(kind="bar", color="skyblue", ax=ax)
    ax.set_title("Média de Descontos por Categoria")
    ax.set_ylabel("Média de Desconto")
    ax.set_xlabel("Categoria")
    ax.tick_params(axis="x", rotation=45)
    salvar(fig, "media_desconto_categoria")

    # --- 6. Média de desconto por categoria e marca ---
    df_mapa = df.groupby(["Categoria", "Marca"])["Desconto"].mean().reset_index()
    print("\nMédia de Desconto por Categoria e Marca:\n",
          df_mapa.sort_values("Desconto", ascending=False).round(4))
    top = df_mapa.loc[df_mapa["Desconto"].idxmax()]
    print("Maior desconto médio (categoria/marca):",
          f"{top['Categoria']} / {top['Marca']} ({top['Desconto']:.1%})")

    # Dispersão estática (o gráfico interativo do original usa plotly e
    # fig.show(), que não salva arquivo em script): tamanho e cor = desconto.
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(
        data=df_mapa, x="Categoria", y="Marca",
        size="Desconto", hue="Desconto", palette="viridis",
        sizes=(100, 600), ax=ax, legend=False,
    )
    ax.set_title("Média de Desconto por Categoria e Marca")
    ax.tick_params(axis="x", rotation=30)
    salvar(fig, "desconto_categoria_marca")

    print("\nGráficos salvos em:", GRAFICOS)


if __name__ == "__main__":
    main()
