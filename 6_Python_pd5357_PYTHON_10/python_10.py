# Zadanie 10

# Funkcja opisująca białko
def charakterystyka_bialka(sekwencja, masa, pI):
    return f"Sekwencja: {sekwencja}, Masa: {masa} Da, Punkt izoelektryczny (pI): {pI}"

# Wywołanie funkcji
opis = charakterystyka_bialka("MAKVTS", 25000, 5.2)

print(opis) # Wynik: Sekwencja: MAKVTS, Masa: 25000 Da, Punkt izoelektryczny (pI): 5.2

# Funkcja wykorzystująca **kwargs
def sumuj_cechy_bialek(**kwargs):
    return kwargs["masa1"] + kwargs["masa2"], (kwargs["pI1"] + kwargs["pI2"]) / 2

# Wywołanie funkcji z **kwargs
suma_mas, srednie_pi = sumuj_cechy_bialek(
    masa1=25000,
    pI1=5.2,
    masa2=30000,
    pI2=6.1
)

print("Suma mas:", suma_mas) # Wynik: Suma mas: 55000
print("Średni punkt izoelektryczny:", srednie_pi) # Wynik: Średni punkt izoelektryczny: 5.65
