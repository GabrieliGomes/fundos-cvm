import pandas as pd

tabela = pd.read_csv("inf_diario_fi_202611.csv", sep=";")

print(tabela.shape)
print(tabela.columns)
print(tabela.head())

print(tabela["CNPJ_FUNDO_CLASSE"].nunique())
print(tabela["DT_COMPTC"].min())
print(tabela["DT_COMPTC"].max())