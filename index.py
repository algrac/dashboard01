from dash import html
import dash
import dash_bootstrap_components as dbc

dash.register_page(__name__, path="/")

sidebar = dbc.Nav(
    [
        dbc.NavLink("🏠 Home", href="/", active="exact"),
        dbc.NavLink("📊 Vendas", href="/vendas", active="exact"),
        dbc.NavLink("👥 Clientes", href="/clientes", active="exact"),
    ],
    vertical=True,
    pills=True,
    className="sidebar"
)

layout = dbc.Container(
    [
        dbc.Row(
            [
                dbc.Col(sidebar, width=2),
                dbc.Col(dash.page_container, width=10)
            ],
            className="mt-4"
        )
    ],
    fluid=True
)
