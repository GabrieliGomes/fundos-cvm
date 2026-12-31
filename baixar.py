import requests

url = "https://dados.cvm.gov.br/dados/FI/DOC/INF_DIARIO/DADOS/inf_diario_fi_202611.zip"

resposta = requests.get(url)

print(resposta.status_code)
print(len(resposta.content))

with open("inf_diario_fi_202611.zip", "wb") as arquivo:
    arquivo.write(resposta.content)

print("Arquivo salvo")

import zipfile

with zipfile.ZipFile("inf_diario_fi_202611.zip") as arquivo_zip:
    arquivo_zip.extractall()

print("Arquivo descompactado")