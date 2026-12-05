# Exemplo com pandas e biblioteca plotly

import pandas as pd #importa a biliboteca pandas
import plotly.express as px #importa a biblioteca plotly

df = pd.read_csv('Aula4/vendas_industriais_500.csv') #importa a base de dados
print (df.head(5))

#Criando o gráfico de barras