import dash
from dash import html

dash.register_page(__name__, path="/")

layout = html.Div(
    [
        html.H2("Dashboard Profissional"),
        html.P("Bem-vindo ao painel! Use o menu ao lado para navegar.")
    ]
)
