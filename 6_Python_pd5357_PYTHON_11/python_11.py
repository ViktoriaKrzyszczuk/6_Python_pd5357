# Zadanie 11

# Klasa bazowa Organizm
class Organizm:

    def __init__(self, nazwa, rodzaj):
        self.nazwa = nazwa # Atrybut nazwa
        self.rodzaj = rodzaj # Atrybut rodzaj

    def opisz(self):
        return f"Organizm: {self.nazwa}, Rodzaj: {self.rodzaj}"

    @staticmethod
    def transkrybuj(sekwencja):
        return sekwencja.replace("T", "U")

# Klasa Bakteria dziedzicząca po klasie Organizm
class Bakteria(Organizm):

    def __init__(self, nazwa, rodzaj, ksztalt):
        super().__init__(nazwa, rodzaj) # Wywołanie konstruktora klasy Organizm
        self.ksztalt = ksztalt # Atrybut kształt

    def opisz(self):
        opis_podstawowy = super().opisz()
        return f"{opis_podstawowy}, Kształt: {self.ksztalt}"

# Utworzenie instancji klasy Bakteria
bakteria1 = Bakteria("Escherichia coli", "bakteria", "pałeczka")
bakteria2 = Bakteria("Streptococcus", "bakteria", "kulisty")

print(bakteria1.opisz()) # Wynik: Organizm: Escherichia coli, Rodzaj: bakteria, Kształt: pałeczka
print(bakteria2.opisz()) # Wynik: Organizm: Streptococcus, Rodzaj: bakteria, Kształt: kulisty

# Użycie metody statycznej transkrybuj
print(Organizm.transkrybuj("ATCG")) # Wynik: AUCG
