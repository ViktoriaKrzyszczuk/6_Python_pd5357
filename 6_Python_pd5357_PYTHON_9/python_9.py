# Zadanie 9

# Zbiór genów
geny = {"BRCA1", "TP53", "EGFR"}

# Słownik genów i ich funkcji
funkcje_genow = {
    "BRCA1": "naprawa DNA",
    "TP53": "regulacja cyklu komórkowego",
    "EGFR": "sygnalizacja wzrostu"
}

# Dodanie nowego elementu do zbioru
geny.add("MYC")

# Dodanie nowej pary klucz-wartość do słownika
funkcje_genow["MYC"] = "regulacja transkrypcji"

# Sprawdzenie elementu w zbiorze
print("BRCA1" in geny) # Wynik: True

# Sprawdzenie klucza w słowniku
print("TP53" in funkcje_genow) # Wynik: True

# Usunięcie elementu ze zbioru
geny.remove("EGFR")

# Wyświetlenie słownika
for klucz, wartosc in funkcje_genow.items():
    print(klucz, "-", wartosc)

# Sprawdzenie długości zbioru
if len(geny) > 3:
    print("Zbiór zawiera więcej niż 3 elementy")
else:
    print("Zbiór zawiera 3 lub mniej elementów")

# Sprawdzenie czy klucz istnieje
if "BRCA1" in funkcje_genow:
    print("Funkcja BRCA1:", funkcje_genow["BRCA1"])

# Łączenie zbiorów
inne_geny = {"KRAS", "ALK"}

polaczone = geny.union(inne_geny)

print("Połączone zbiory:")
print(polaczone)
