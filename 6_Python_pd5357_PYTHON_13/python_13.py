#13

# Import własnego modułu biologia
import biologia

# Import modułu os do pracy z folderami i plikami
import os

# Import modułu datetime do pobrania aktualnej daty i czasu
import datetime

# Wyświetlenie wyniku działania funkcji opis_komorki()
print(biologia.opis_komorki()) # Wynik: Komórka to podstawowa jednostka życia.

# Nazwa katalogu, który zostanie utworzony
nazwa_katalogu = "dane_bio"

# Utworzenie katalogu dane_bio, jeśli jeszcze nie istnieje
if not os.path.exists(nazwa_katalogu):
    os.mkdir(nazwa_katalogu)

# Przykładowa sekwencja DNA z polecenia
sekwencja_dna = "AGCTTAGCTAAGGCT"

# Liczenie nukleotydów za pomocą funkcji z modułu biologia
wynik = biologia.licz_nukleotydy(sekwencja_dna)

# Pobranie aktualnej daty i czasu
czas = datetime.datetime.now()

# Utworzenie ścieżki do pliku nukleotydy.txt w katalogu dane_bio
sciezka = os.path.join(nazwa_katalogu, "nukleotydy.txt")

# Zapis wyników do pliku nukleotydy.txt
with open(sciezka, "w") as plik:
    plik.write("Wyniki liczenia nukleotydów:\n")
    plik.write(str(wynik) + "\n")
    plik.write("Czas utworzenia pliku:\n")
    plik.write(str(czas))

# Komunikat końcowy
print("Wyniki zapisano do pliku nukleotydy.txt.")