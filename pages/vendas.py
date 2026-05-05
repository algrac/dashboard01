import dash
from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd

dash.register_page(__name__, path="/vendas")

df = pd.DataFrame({
    "categoria": ["A", "A", "B", "B"],
    "produto": ["X", "Y", "X", "Y"],
    "vendas": [100, 150, 80, 120]
})

layout = dbc.Container(
    [
        html.H3("Análise de Vendas"),
        dcc.Dropdown(df["categoria"].unique(), id="filtro"),
        dcc.Graph(id="grafico_vendas")
    ],
    fluid=True
)

@dash.callback(
    Output("grafico_vendas", "figure"),
    Input("filtro", "value")
)
def atualizar(categoria):
    dff = df[df["categoria"] == categoria]
    fig = px.bar(dff, x="produto", y="vendas", title=f"Vendas da categoria {categoria}")
    return fig
