#12

# Własny wyjątek dla nieprawidłowej sekwencji DNA
class NieprawidlowaSekwencjaDNA(Exception):
    pass


# Odczyt danych z pliku
try:
    with open("sekwencje.txt", "r") as plik:
        zawartosc = plik.read()
        print("Zawartość pliku sekwencje.txt:")
        print(zawartosc)

except FileNotFoundError:
    print("Nie znaleziono pliku sekwencje.txt.")


# Pobranie sekwencji DNA od użytkownika
nowa_sekwencja = input("Podaj nową sekwencję DNA: ")


# Sprawdzenie, czy sekwencja zawiera tylko A, T, C, G
dozwolone_nukleotydy = set("ATCG")

if not set(nowa_sekwencja.upper()).issubset(dozwolone_nukleotydy):
    raise NieprawidlowaSekwencjaDNA("Sekwencja zawiera niedozwolone znaki")


# Zapis sekwencji do pliku
with open("nowa_sekwencja.txt", "w") as plik:
    plik.write(nowa_sekwencja.upper())


print("Nowa sekwencja DNA została zapisana do pliku nowa_sekwencja.txt.")