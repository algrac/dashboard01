import dash
from dash import html

dash.register_page(__name__, path="/clientes")

layout = html.Div(
    [
        html.H3("Clientes"),
        html.P("Página de análise de clientes.")
    ]
)
