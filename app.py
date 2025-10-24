import plotly.express as px
from dash import Dash, dcc, html

app = Dash()

datos = px.data.tips() # Iniciamos una aplicación
# Guardo el gráfico en una variable
mi_figura = px.pie(datos, names="sex", values="tip")
datos2 = px.data.gapminder()
misegundafigura = px.bar(datos2, x="year", y='pop')   


app.layout = html.Div([
    html.H1("Gráfico de Tarta de Propinas por Sexo"),
    dcc.Graph(figure=mi_figura),
    html.H1("Gráfico de Barras de Población por Año"),
    dcc.Graph(figure=misegundafigura)
])

app.run(debug=True, use_reloader=False)