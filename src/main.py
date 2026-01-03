import zipfile

import numpy as np
import pandas as pd

zip_path = "./data/vendas.zip"
csv_name = "vendas.csv"

try:
    with zipfile.ZipFile(zip_path) as z:
        if len(z.namelist()) == 0:
            raise ValueError("O arquivo ZIP está vazio.")

        if csv_name not in z.namelist():
            raise FileNotFoundError(f"O arquivo {csv_name} não está dentro do ZIP.")

        with z.open("vendas.csv") as f:
            df = pd.read_csv(f)

    print("Arquivo lido com sucesso!")
    print("Linhas e Colunas:", df.shape)

    df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"])
    df["Transaction_Month"] = df["Transaction_Date"].dt.strftime("%B")

    print("\nVerificando valores nulos:")
    print(df.isnull().sum())

    conditions = [
        df["Purchase_Amount"] > 1000,
        (df["Purchase_Amount"] >= 500) & (df["Purchase_Amount"] <= 1000),
        df["Purchase_Amount"] < 500,
    ]

    classes = ["Alto valor", "Médio valor", "Baixo valor"]

    df["Average_Ticket_Price_Rating"] = np.select(
        conditions, classes, default="Não classificado"
    )

    print("\nLinhas Duplicadas:", df.duplicated().sum())

    df.to_csv("./output/vendas_tratadas.csv", index=False)

except FileNotFoundError:
    print("❌ ERRO: O arquivo data/vendas.zip não foi encontrado.")
except zipfile.BadZipFile:
    print("❌ ERRO: O arquivo ZIP está corrompido ou não é um ZIP válido.")
except ValueError as e:
    print(f"❌ ERRO: {e}")
except Exception as e:
    print(f"⚠️ Ocorreu um erro inesperado: {e}")
