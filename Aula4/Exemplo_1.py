# Exemplo com pandas e biblioteca plotly

import pandas as pd #importa a biliboteca pandas
import plotly.express as px #importa a biblioteca plotly

df = pd.read_csv('Base_de_Dados/vendas_industriais_500.csv') #importa a base de dados
print (df.head(5))

#Criando o gráfico de barras

#Cria um agrupamento de valores do faturamento dos produtos e realiza a soma
dados = df.groupby("produto",as_index=False)["faturamento_rs"].sum() 

#Cria a variavel figura para armazenar o gráfico
fig = px.bar(dados,x="produto",y="faturamento_rs",color ="produto", title = "Faturamento total por produto",
             text_auto = True)
fig.show()
