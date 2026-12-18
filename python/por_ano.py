import matplotlib.pyplot as plt
import pandas as pd
from db import engine

df = pd.read_sql(
    "SELECT ocorrencia_dia, ocorrencia_classificacao FROM ocorrencia",
    engine,
)

# texto/data do banco -> datetime do pandas, e extrai o ano;
df["ocorrencia_dia"] = pd.to_datetime(df["ocorrencia_dia"])
df["ano"] = df["ocorrencia_dia"].dt.year

# o último ano é parcial (dados só até maio/2026), então fica fora do gráfico;
ano_parcial = df["ano"].max()
print(f"Ano parcial removido: {ano_parcial}")
df = df[df["ano"] < ano_parcial]

# tabela: uma linha por ano, uma coluna por classificação;
tabela = pd.crosstab(df["ano"], df["ocorrencia_classificacao"])
tabela = tabela[["ACIDENTE", "INCIDENTE GRAVE", "INCIDENTE"]]  # acidentes embaixo;
print(tabela)

tabela.plot.bar(stacked=True, figsize=(12, 5))
plt.title("Ocorrências por ano e classificação")
plt.xlabel("")
plt.ylabel("Ocorrências")
plt.xticks(rotation=0)
plt.legend(title="Classificação")
plt.tight_layout()
plt.savefig("graficos/ocorrencias_por_ano.png", dpi=200, bbox_inches="tight")