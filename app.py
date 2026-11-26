import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

# 1. Ler o arquivo CSV em um DataFrame
df = pd.read_csv('ecommerce_estatistica.csv', index_col=0)

# 2. Escolher as colunas (troque pelos nomes que existem no seu arquivo)
NUMERO_1 = 'Preço'
NUMERO_2 = 'Nota'
CATEGORIA = 'Marca'

faltando = [c for c in (NUMERO_1, NUMERO_2, CATEGORIA) if c not in df.columns]
if faltando:
    raise SystemExit(f'Colunas não encontradas: {faltando}\n'
                     f'Colunas do arquivo: {list(df.columns)}')

# Contagem das 10 categorias mais frequentes
contagem = df[CATEGORIA].value_counts().head(10).reset_index()
contagem.columns = [CATEGORIA, 'Quantidade']

# 3. Criar os gráficos
graficos = [
    px.histogram(df, x=NUMERO_1, title=f'Histograma de {NUMERO_1}'),
    px.scatter(df, x=NUMERO_1, y=NUMERO_2,
               title=f'Dispersão: {NUMERO_1} x {NUMERO_2}'),
    px.imshow(df.select_dtypes('number').corr(), text_auto='.2f',
              aspect='auto', height=800, title='Mapa de calor das correlações'),
    px.bar(contagem, x=CATEGORIA, y='Quantidade',
           title=f'10 maiores em {CATEGORIA}'),
    px.pie(contagem, names=CATEGORIA, values='Quantidade',
           title=f'Participação entre as 10 maiores em {CATEGORIA}'),
    px.violin(df, x=NUMERO_1, box=True,
              title=f'Densidade de {NUMERO_1}'),
    px.scatter(df, x=NUMERO_1, y=NUMERO_2, trendline='ols',
               trendline_color_override='red',
               title=f'Regressão: {NUMERO_1} x {NUMERO_2}'),
]

# 4. Criar a aplicação Dash
app = Dash(__name__)

app.layout = html.Div(
    [html.H1('Análise de E-commerce')]
    + [dcc.Graph(figure=grafico) for grafico in graficos]
)

# 5. Executar a aplicação
if __name__ == '__main__':
    app.run(debug=True)