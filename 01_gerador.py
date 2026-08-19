import csv
import random
from datetime import datetime, timedelta

ARQUIVO_SAIDA = "transacoes_brutas.csv"

transacoes = []

data_inicial = datetime(2026, 8, 1)

for i in range(1, 21):
    data = data_inicial + timedelta(days=random.randint(0, 4))

    tipo = random.choice(["CREDITO", "DEBITO"])

    valor = round(random.uniform(10, 1000), 2)

    transacoes.append({
        "id": i,
        "data": data.strftime("%Y-%m-%d"),
        "tipo": tipo,
        "valor": valor
    })

random.shuffle(transacoes)

with open(ARQUIVO_SAIDA, "w", newline="", encoding="utf-8") as arquivo:
    campos = ["id", "data", "tipo", "valor"]

    escritor = csv.DictWriter(
        arquivo,
        fieldnames=campos,
        delimiter=";"
    )

    escritor.writeheader()
    escritor.writerows(transacoes)

print(f"Arquivo {ARQUIVO_SAIDA} gerado com sucesso!")
print(f"Total de transações: {len(transacoes)}")