from pathlib import Path

import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

studenci = pd.DataFrame({
    "Nr_albumu": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Ocena": [4.5, 3.0, 5.0, 4.0, 2.5],
    "WiekS": [22, 21, 24, 23, 25],
})
print(studenci, end="\n\n")

print("a) Ocena > 4:")
print(studenci[studenci["Ocena"] > 4], end="\n\n")

print("b) Sortowanie według wieku:")
print(studenci.sort_values("WiekS"), end="\n\n")

print("c) Średni wiek w grupach ocen:")
print(studenci.groupby("Ocena")["WiekS"].mean(), end="\n\n")

poprawa = pd.DataFrame({
    "Nr_albumu": [5],
    "Ocena": [3.5],
})
protokol = pd.merge(studenci, poprawa, on="Nr_albumu", how="left", suffixes=("", "_poprawa"))
print("d) Protokół z poprawą (klucz: Nr_albumu, bo jest unikalny dla każdego studenta):")
print(protokol, end="\n\n")

plik = Path(__file__).parent / "studenci.csv"
protokol.to_csv(plik, index=False, encoding="utf-8")
print(f"e) Zapisano do pliku {plik.name}", end="\n\n")

wczytane = pd.read_csv(plik)
print("f) Dane wczytane z pliku:")
print(wczytane)
print("Wczytanie poprawne:", wczytane.equals(protokol), end="\n\n")

nowy = pd.DataFrame([{
    "Nr_albumu": 6,
    "Imię": "Patryk",
    "Nazwisko": "Smyk",
    "Ocena": 5.0,
    "WiekS": 21,
}])
studenci = pd.concat([studenci, nowy], ignore_index=True)
print("g) Po dodaniu nowego studenta:")
print(studenci, end="\n\n")

print("h) Unikalne oceny:", studenci["Ocena"].unique())

print("i) Liczba studentów z oceną 5:", (studenci["Ocena"] == 5).sum())
