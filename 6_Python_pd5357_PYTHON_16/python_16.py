#16

# Import biblioteki NumPy
import numpy as np

# Import biblioteki Matplotlib
import matplotlib.pyplot as plt

# Nazwy genów
geny = ['GenA', 'GenB', 'GenC']

# Nazwy próbek
proby = ['Proba1', 'Proba2', 'Proba3']

# Dane ekspresji genów
ekspresja = np.array([
    [5.1, 2.3, 7.8],  # Ekspresja GenA
    [3.2, 4.5, 6.1],  # Ekspresja GenB
    [4.8, 5.5, 3.9]   # Ekspresja GenC
])

# Wykres liniowy
plt.figure(figsize=(6, 4))

for i, gen in enumerate(geny):
    plt.plot(proby, ekspresja[i], marker='o', label=gen)

# Tytuł wykresu
plt.title("Wykres liniowy ekspresji genów")

# Opisy osi
plt.xlabel("Próbki")
plt.ylabel("Ekspresja")

# Legenda
plt.legend()

# Siatka
plt.grid(True)

# Zapis wykresu do pliku PNG
plt.savefig("ekspresja_genow.png")

# Wyświetlenie wykresu
plt.show()

# Wykres słupkowy
plt.figure(figsize=(6, 4))

width = 0.2
x = np.arange(len(proby))

for i, gen in enumerate(geny):
    plt.bar(x + i * width, ekspresja[i], width, label=gen)

plt.xticks(x + width, proby)

# Tytuł
plt.title("Wykres słupkowy ekspresji genów")

# Opisy osi
plt.xlabel("Próbki")
plt.ylabel("Ekspresja")

# Legenda
plt.legend()

# Wyświetlenie wykresu
plt.show()

# Wykres rozrzutu
plt.figure(figsize=(6, 4))

plt.scatter(ekspresja[0], ekspresja[1])

# Tytuł
plt.title("Porównanie GenA i GenB")

# Opisy osi
plt.xlabel("Ekspresja GenA")
plt.ylabel("Ekspresja GenB")

# Siatka
plt.grid(True)

# Wyświetlenie wykresu
plt.show()
