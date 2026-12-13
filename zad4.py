from pathlib import Path

import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

pracownicy = pd.DataFrame({
    "ID": [1, 2, 3, 4, 5],
    "Imię": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
    "Nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
    "Stanowisko": ["Manager", "Programista", "Konsultant", "Programista", "Manager"],
    "Wiek": [35, 28, 40, 30, 45],
    "Pensja": [8000, 4500, 6000, 5500, 7000],
})
print(pracownicy, end="\n\n")

print("a) Pensja > 5000 PLN:")
print(pracownicy[pracownicy["Pensja"] > 5000], end="\n\n")

print("b) Sortowanie według wieku:")
print(pracownicy.sort_values("Wiek"), end="\n\n")

print("c) Średnia pensja na stanowisku:")
print(pracownicy.groupby("Stanowisko")["Pensja"].mean(), end="\n\n")

zmiany = pd.DataFrame({
    "ID": [2, 4],
    "Stanowisko": ["Starszy Programista", "Kierownik Zespołu"],
    "Pensja": [6500, 7500],
})
polaczone = pd.merge(pracownicy, zmiany, on="ID", how="left", suffixes=("", "_po_awansie"))
print("d) Połączenie z ramką zmian stanowisk (klucz: ID):")
print(polaczone, end="\n\n")

plik = Path(__file__).parent / "pracownicy.csv"
polaczone.to_csv(plik, index=False, encoding="utf-8")
print(f"e) Zapisano do pliku {plik.name}", end="\n\n")

wczytane = pd.read_csv(plik)
print("f) Dane wczytane z pliku:")
print(wczytane)
print("Wczytanie poprawne:", wczytane.equals(polaczone))
