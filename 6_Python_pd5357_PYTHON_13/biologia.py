# Moduł biologia

# Import Counter z modułu collections
from collections import Counter

# Funkcja zwracająca opis komórki
def opis_komorki():
    return "Komórka to podstawowa jednostka życia."

# Funkcja licząca nukleotydy w sekwencji DNA
def licz_nukleotydy(sekwencja):
    return Counter(sekwencja)