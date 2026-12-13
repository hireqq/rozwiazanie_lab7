from pathlib import Path

import pandas as pd

sciezka = Path(__file__).parent / "demografia.csv"
df = pd.read_csv(sciezka, decimal=".", na_values=[".", "NA", "n/a", "NaN"])
df["KRAJE"] = df["KRAJE"].str.strip()

dane = df.drop(columns="KRAJE")
maksima = dane.max()
rok = maksima.idxmax()
wiersz = dane[rok].idxmax()

print(f"Największy przyrost ludności we wszystkich latach: {maksima.max()}")
print(f"Rok: {rok}")
print(f"Kraj: {df.loc[wiersz, 'KRAJE']}")
