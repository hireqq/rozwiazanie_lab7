from pathlib import Path

import pandas as pd

sciezka = Path(__file__).parent / "demografia.csv"
df = pd.read_csv(sciezka, decimal=".", na_values=[".", "NA", "n/a", "NaN"])
df["KRAJE"] = df["KRAJE"].str.strip()

indeks = df["2022"].idxmax(skipna=True)
print(f"Największy przyrost ludności w 2022 roku: {df.loc[indeks, 'KRAJE']} ({df.loc[indeks, '2022']})")
