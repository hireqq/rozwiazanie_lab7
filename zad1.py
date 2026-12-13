from pathlib import Path

import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

sciezka = Path(__file__).parent / "demografia.csv"
df = pd.read_csv(sciezka, decimal=".", na_values=[".", "NA", "n/a", "NaN"])
df["KRAJE"] = df["KRAJE"].str.strip()
print(df)
