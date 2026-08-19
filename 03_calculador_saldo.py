import csv
from collections import defaultdict

ARQUIVO_ENTRADA = "transacoes_ordenadas.csv"
ARQUIVO_SAIDA = "resumo_diario.csv"

resumo = defaultdict(
    lambda: {
        "quantidade": 0,
        "creditos": 0.0,
        "debitos": 0.0
    }
)

with open(ARQUIVO_ENTRADA, "r", newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")

    for linha in leitor:
        data = linha["data"]
        tipo = linha["tipo"]
        valor = float(linha["valor"])

        resumo[data]["quantidade"] += 1

        if tipo == "CREDITO":
            resumo[data]["creditos"] += valor

        elif tipo == "DEBITO":
            resumo[data]["debitos"] += valor

with open(ARQUIVO_SAIDA, "w", newline="", encoding="utf-8") as arquivo:
    campos = [
        "data",
        "quantidade_operacoes",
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

    for data in sorted(resumo):
        quantidade = resumo[data]["quantidade"]
        creditos = resumo[data]["creditos"]
        debitos = resumo[data]["debitos"]

        saldo = creditos - debitos

        escritor.writerow({
            "data": data,
            "quantidade_operacoes": quantidade,
            "total_creditos": f"{creditos:.2f}",
            "total_debitos": f"{debitos:.2f}",
            "saldo": f"{saldo:.2f}"
        })

print(f"Arquivo {ARQUIVO_SAIDA} gerado com sucesso!")
print(f"Total de dias processados: {len(resumo)}")