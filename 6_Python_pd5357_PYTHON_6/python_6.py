# Zadanie 6

# Pierwsza sekwencja DNA
sekwencja_dna1 = "ATCG"

# Druga sekwencja DNA
sekwencja_dna2 = "GCTA"

# Połączenie sekwencji DNA
polaczona_sekwencja = sekwencja_dna1 + sekwencja_dna2

print(polaczona_sekwencja) # Wynik: ATCGGCTA

# Wycięcie fragmentu sekwencji
fragment = polaczona_sekwencja[2:6]

print(fragment) # Wynik: CGGC

# Liczenie wystąpień nukleotydu A
liczba_A = polaczona_sekwencja.count("A")

# Wyszukiwanie pierwszego wystąpienia G
pozycja_G = polaczona_sekwencja.find("G")

# Formatowanie wyniku za pomocą f-string
wynik = f"Liczba A: {liczba_A}, Pozycja G: {pozycja_G}"

print(wynik) # Wynik: Liczba A: 2, Pozycja G: 3

# Użycie znaku nowej linii
print(f"Sekwencja DNA:\n{polaczona_sekwencja}") # Wynik: Sekwencja DNA: ATCGGCTA
