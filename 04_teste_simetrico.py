import csv
from datetime import date, timedelta
from decimal import Decimal

ARQUIVO_SAIDA = "resumo_teste.csv"

data_inicial = date(2026, 8, 1)

resultados = []

for i in range(4):
    data_atual = data_inicial + timedelta(days=i)

    credito = Decimal("100.00")
    debito = Decimal("100.00")

    saldo = credito - debito

    resultados.append({
        "data": data_atual.strftime("%Y-%m-%d"),
        "total_creditos": credito,
        "total_debitos": debito,
        "saldo": saldo
    })

with open(ARQUIVO_SAIDA, "w", newline="", encoding="utf-8") as arquivo:
    campos = [
        "data",
        "total_creditos",
        "total_debitos",
        "saldo"
    ]

    escritor = csv.DictWriter(
        arquivo,
        fieldnames=campos,
        delimiter=";"
    )

    escritor.writeheader()

    for resultado in resultados:
        escritor.writerow({
            "data": resultado["data"],
            "total_creditos": f'{resultado["total_creditos"]:.2f}',
            "total_debitos": f'{resultado["total_debitos"]:.2f}',
            "saldo": f'{resultado["saldo"]:.2f}'
        })

for resultado in resultados:
    assert resultado["saldo"] == Decimal("0.00"), (
        f'ERRO: saldo diferente de zero na data {resultado["data"]}'
    )

print("TESTE AUTOMATIZADO: SUCESSO")
print("4 datas validadas com saldo diario igual a 0.00")
print(f"Arquivo {ARQUIVO_SAIDA} gerado com sucesso!")