# Análise de Preços e Descontos

> ⚠️ **Dados fictícios de exemplo.** A base `data/precos_exemplo.csv` foi gerada
> artificialmente (seed 42, 300 linhas) apenas para demonstrar esta análise.
> **Não são dados reais de nenhuma loja ou empresa** e nenhum resultado aqui
> descreve preços ou descontos de verdade.

## Pergunta de negócio

Como variam preços e descontos por categoria e marca, e onde o desconto
médio é maior?

## O que foi feito

- Leitura e descrição da base de exemplo com pandas.
- Média e mediana de `Preco_Normal` por categoria, e comparação entre elas.
- Desvio padrão de preço por categoria e boxplot da categoria com maior desvio.
- Média de `Desconto` por categoria (gráfico de barras).
- Média de desconto por categoria e marca (gráfico de dispersão).

## Como rodar

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python analise_precos.py
```

Os gráficos são salvos em `graficos/` em PNG e SVG.

## Dados

- Arquivo: `data/precos_exemplo.csv` — 300 linhas, dados fictícios.
- Colunas:
  - `Categoria` — Eletrônicos (60), Roupas (60), Alimentos (60), Casa (60) ou Beleza (60).
  - `Marca` — 2 a 3 marcas fictícias por categoria.
  - `Preco_Normal` — preço normal em R$.
  - `Desconto` — fração de desconto, de 0 a 0,50 (ex.: 0,15 = 15%).

## Resultados (calculados da base de exemplo)

### Preço por categoria

| Categoria | Preço médio | Preço mediano | Desvio padrão |
|---|---:|---:|---:|
| Eletrônicos | R$ 1.623,46 | R$ 1.459,12 | R$ 945,11 |
| Casa | R$ 338,27 | R$ 294,77 | R$ 235,20 |
| Roupas | R$ 118,54 | R$ 92,04 | R$ 92,54 |
| Beleza | R$ 87,45 | R$ 74,54 | R$ 55,25 |
| Alimentos | R$ 29,91 | R$ 23,86 | R$ 23,15 |

- Em **todas** as categorias, a média está acima da mediana — ou seja, há
  produtos mais caros puxando a média para cima em cada categoria.
- **Categoria com maior desvio padrão: Eletrônicos (R$ 945,11)** — os preços
  variam muito mais nessa categoria do que nas demais.

### Boxplot — Eletrônicos (maior desvio)

![Boxplot de Preco_Normal para Eletrônicos](graficos/boxplot_maior_desvio.svg)

### Desconto médio por categoria

- Roupas: **25,4%**
- Beleza: 19,4%
- Casa: 18,4%
- Eletrônicos: 11,1%
- Alimentos: **9,5%**

![Média de Descontos por Categoria](graficos/media_desconto_categoria.svg)

### Desconto médio por categoria e marca

- **Maior desconto médio: Roupas / Tessela — 26,9%**, seguida de
  Roupas / Vestia — 23,9%.
- Menores descontos médios: Alimentos / Nutriva — 8,5% e
  Alimentos / Campo Verde — 8,5%.

![Média de Desconto por Categoria e Marca](graficos/desconto_categoria_marca.svg)

## Conclusão

Nos dados de exemplo, **Roupas é a categoria com o maior desconto médio
(25,4%)**, enquanto Alimentos tem o menor (9,5%). **Eletrônicos é a
categoria com preços mais dispersos** (desvio padrão de R$ 945,11) — ou
seja, é onde a faixa de preços é mais ampla. Como a base é fictícia e
pequena (300 linhas), essa conclusão vale para este exemplo — com dados
reais, o mesmo roteiro de análise poderia ser aplicado para verificar se
o padrão se mantém.

## Tecnologias

Python, pandas, matplotlib, seaborn e plotly.
