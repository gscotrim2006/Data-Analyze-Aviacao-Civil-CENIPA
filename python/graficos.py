import matplotlib.pyplot as plt
import pandas as pd
from db import engine

def grafico_barras(consulta, x, y, titulo, xlabel, arquivo):
  df = pd.read_sql(consulta, engine)
  print(f"\n{titulo}")
  print(df)

  df.plot.barh(x=x, y=y, legend=False)
  plt.gca().invert_yaxis()
  plt.title(titulo)
  plt.xlabel(xlabel)
  plt.ylabel("")
  plt.tight_layout()
  plt.savefig(f"graficos/{arquivo}", dpi=200, bbox_inches="tight")
  plt.close() # "fecha" a figura;

# 4.1.1
grafico_barras(
    """
    SELECT ocorrencia_cidade, COUNT(*) AS total_ocorrencias
    FROM ocorrencia
    GROUP BY ocorrencia_cidade
    ORDER BY total_ocorrencias DESC
    LIMIT 10
    """,
    x="ocorrencia_cidade",
    y="total_ocorrencias",
    titulo="10 cidades com mais ocorrências",
    xlabel="Ocorrências",
    arquivo="cidades.png",
)

# 4.1.2
grafico_barras(
    """
    SELECT f.fator_nome, SUM(ao.aeronave_fatalidades_total) AS total_fatalidades
    FROM fator f
    JOIN fator_ocorrencia fo ON f.codigo_fator = fo.codigo_fator
    JOIN aeronave_ocorrencia ao ON fo.codigo_ocorrencia = ao.codigo_ocorrencia
    GROUP BY f.fator_nome
    HAVING SUM(ao.aeronave_fatalidades_total) > 0
    ORDER BY total_fatalidades DESC
    LIMIT 10
    """,
    x="fator_nome",
    y="total_fatalidades",
    titulo="10 fatores contribuintes mais associados a fatalidades",
    xlabel="Fatalidades",
    arquivo="fatores.png",
)
