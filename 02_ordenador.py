import csv

ARQUIVO_ENTRADA = "transacoes_brutas.csv"
ARQUIVO_SAIDA = "transacoes_ordenadas.csv"

transacoes = []

with open(ARQUIVO_ENTRADA, "r", newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")

    for linha in leitor:
        transacoes.append(linha)

transacoes_ordenadas = sorted(
    transacoes,
    key=lambda transacao: (
        transacao["data"],
        int(transacao["id"])
    )
)

with open(ARQUIVO_SAIDA, "w", newline="", encoding="utf-8") as arquivo:
    campos = ["id", "data", "tipo", "valor"]

    escritor = csv.DictWriter(
        arquivo,
        fieldnames=campos,
        delimiter=";"
    )

    escritor.writeheader()
    escritor.writerows(transacoes_ordenadas)

print(f"Arquivo {ARQUIVO_SAIDA} gerado com sucesso!")
print(f"Total de transações ordenadas: {len(transacoes_ordenadas)}")