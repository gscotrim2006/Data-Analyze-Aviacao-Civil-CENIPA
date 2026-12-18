import matplotlib.pyplot as plt
import pandas as pd
from db import engine

# nomes diferentes da mesma fabricante -> nome único;
MAPA = {
    "BOEING COMPANY": "BOEING",
    "AIRBUS S.A.S.": "AIRBUS",
    "AIRBUS INDUSTRI": "AIRBUS",
    "AIRBUS INDUSTRIE": "AIRBUS",
    "NEIVA INDUSTRIA AERONAUTICA": "NEIVA",
    "SIKORSKY AIRCRAFT": "SIKORSKY",
    "CIRRUS DESIGN": "CIRRUS",
    "FLYER INDUSTRIA AERONAUTICA LTDA": "FLYER",
    "DIAMOND AIRCRAFT": "DIAMOND",
    "MITSUBISHI AIRCRAFT": "MITSUBISHI",
    "EUROCOPTER FRANCE": "EUROCOPTER",
    "EUROCOPTER DEUTSCHLAND": "EUROCOPTER",
    "AEROALCOOL TECNOLOGIA LTDA": "AEROALCOOL",
    "AEROBRAVO IND. AERONÁUTICA LTDA.": "AEROBRAVO",
    "AEROBRAVO LTDA": "AEROBRAVO",
    "AEROCENTRO AERONAVES": "AEROCENTRO",
    "AIRBUS INDUSTRI": "AIRBUS",
    "AIRBUS S.A.S": "AIRBUS",
    "AIRBUS HELICOPTERS DEUTSCHLAND": "AIRBUS HELICOPTERS",
    "ATR - GIE AVIONS DE TRANSPORT RÉGIONAL.": "ATR - GIE AVIONS DE TRANSPORT RÉGIONAL",
    "CONSTRUZIONI AERONAUTICHE TECNAM S.P.A.": "TECNAM",
    "CONSTRUZIONI AERONAUTICHE TECNAM SRL": "TECNAM",
    "TECNAM CONSTRUZIONE AERONAUTICHE": "TECNAM",
    "TECNAM CONSTRUZIONI AERONAUTICHE": "TECNAM",
    "DASSAULT": "DASSAULT AVIATION",
    "EDRA AERONÁUTICA LTDA": "EDRA",
    "GULFSTREAM AEROSPACE": "GULFSTREAM",
    "IBRAEX COMÉRCIO E IMPORT AERONAVES LTDA": "IBRAEX COMERCIO E IMPORTACAO DE AERONAVES",
    "LEONARDO": "LEONARDO S.P.A",
    "LEONARDO S.P.A.": "LEONARDO S.P.A",
    "LET AIRCRAFT": "LET AIRCRAFT INDUSTRIES",
    "MICROLEVE COMERCIO E INDUSTRIA LTDA": "MICROLEVE",
    "MIL": "MIL HELICOPTER",
    "NORTH AMERICAN": "NORTH AMERICAN AVIATION",
    "PARADISE INDUSTRIA AERONÁUTICA LTDA": "PARADISE",
    "PIPER AIRCRAF": "PIPER AIRCRAFT",
    "TECNAM": "TECNAM",
    "VECTOR ULTRALIGHT INDUSTRIA E COMERCIO": "VECTOR ULTRALIGHT",
}

PREFIXOS = {
    "FLYER": "FLYER",
    "INPAER": "INPAER",
    "MONTAER": "MONTAER",
    "TRIKE": "TRIKE ICAROS",
}

# uma linha por (ocorrência, aeronave), só com o fabricante;
df = pd.read_sql(
    """
    SELECT a.aeronave_fabricante AS fabricante
    FROM aeronave_ocorrencia ao
    JOIN aeronave a ON a.aeronave_matricula = ao.aeronave_matricula
    """,
    engine,
)

# remove dados ausentes e padroniza o texto;
df = df.dropna(subset=["fabricante"])
df["fabricante"] = df["fabricante"].str.strip().str.upper()
df = df[df["fabricante"] != "DESCONHECIDO"].copy()

# aplica o mapa de unificação;
df["fabricante_limpo"] = df["fabricante"].replace(MAPA)
for prefixo, nome in PREFIXOS.items():
    df.loc[df["fabricante_limpo"].str.startswith(prefixo), "fabricante_limpo"] = nome

antes = df["fabricante"].value_counts().head(10)
depois = df["fabricante_limpo"].value_counts().head(10)

print(f"Nomes distintos: {df['fabricante'].nunique()} -> {df['fabricante_limpo'].nunique()}")
print("\nDepois da limpeza (top 30):")
print(df["fabricante_limpo"].value_counts().head(30))

contagem = df["fabricante_limpo"].value_counts().sort_index()

# lista gerada em arquivo txt para fazer o agrupamento manualmente:
# todos os nomes, em ordem alfabética;
#with open("graficos/fabricantes_todos.txt", "w", encoding="utf-8") as f:
#    f.write(contagem.to_string())
# só nomes que compartilham a primeira palavra com outro nome (lista curta de suspeitos);
#primeira = pd.Series(contagem.index).str.split().str[0]
#suspeitos = contagem[primeira.duplicated(keep=False).values]
#with open("graficos/fabricantes_suspeitos.txt", "w", encoding="utf-8") as #f:
#    f.write(suspeitos.to_string())

# gráfico lado a lado;
fig, eixos = plt.subplots(1, 2, figsize=(14, 5), sharex=True)
for eixo, serie, titulo in (
    (eixos[0], antes, "Antes da limpeza"),
    (eixos[1], depois, "Depois da limpeza"),
):
    serie.plot.barh(ax=eixo)
    eixo.invert_yaxis()
    eixo.set_title(titulo)
    eixo.set_xlabel("Ocorrências")
    eixo.set_ylabel("")

fig.suptitle("10 fabricantes com mais ocorrências")
fig.tight_layout()
fig.savefig("graficos/fabricantes.png", dpi=300, bbox_inches="tight")