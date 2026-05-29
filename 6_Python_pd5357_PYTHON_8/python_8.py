# Zadanie 8

# Lista nukleotydów
nukleotydy = ['A', 'T', 'G', 'C', 'A', 'T', 'G', 'G']

# Krotka z zasadami azotowymi
zasady_azotowe = ('Adenina', 'Tymina', 'Cytozyna', 'Guanina')

# Wyświetlenie pierwszego i ostatniego elementu listy
print(nukleotydy[0]) # Wynik: A
print(nukleotydy[-1]) # Wynik: G

# Wyświetlenie pierwszego i ostatniego elementu krotki
print(zasady_azotowe[0]) # Wynik: Adenina
print(zasady_azotowe[-1]) # Wynik: Guanina

# Modyfikacja elementu listy
nukleotydy[1] = 'U'

print(nukleotydy) # Wynik: ['A', 'U', 'G', 'C', 'A', 'T', 'G', 'G']

# Dodanie elementu do listy
nukleotydy.append('A')

print(nukleotydy) # Wynik: ['A', 'U', 'G', 'C', 'A', 'T', 'G', 'G', 'A']

# Iteracja po liście
for nukleotyd in nukleotydy:
    print(nukleotyd)

# Iteracja po krotce
for zasada in zasady_azotowe:
    print(zasada)

# List comprehension
male_litery = [n.lower() for n in nukleotydy]

print(male_litery) # Wynik: ['a', 'u', 'g', 'c', 'a', 't', 'g', 'g', 'a']
