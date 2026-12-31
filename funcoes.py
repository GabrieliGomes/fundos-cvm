def nome_do_arquivo(ano, mes):
    return f"inf_diario_fi_{ano}{mes:02d}.zip"

print(nome_do_arquivo(2026, 11))
print(nome_do_arquivo(2026, 3))

meses = [9, 10, 11]

for mes in meses:
    print(nome_do_arquivo(2026, mes))

print("Últimos 12 meses:")
print(nome_do_arquivo(2025, 12))

for mes in range(1, 12):
    print(nome_do_arquivo(2026, mes))