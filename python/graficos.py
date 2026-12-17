import os

import matplotlib.pyplot as plt
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine

load_dotenv()

url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME"),
)
engine = create_engine(url)

consulta = """
SELECT ocorrencia_cidade, COUNT(*) AS total_ocorrencias
FROM ocorrencia
GROUP BY ocorrencia_cidade
ORDER BY total_ocorrencias DESC
LIMIT 10
"""

df = pd.read_sql(consulta, engine)  # o resultado vira uma tabela (DataFrame)
print(df)

df.plot.barh(x="ocorrencia_cidade", y="total_ocorrencias", legend=False)
plt.gca().invert_yaxis()  # maior valor no topo
plt.title("10 cidades com mais ocorrências")
plt.xlabel("Ocorrências")
plt.ylabel("")
plt.tight_layout()
plt.savefig("graficos/cidades.png", dpi=150)
