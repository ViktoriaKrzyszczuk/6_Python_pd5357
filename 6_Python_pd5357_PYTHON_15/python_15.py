#15

# Import bibliotek Pandas i NumPy
import pandas as pd
import numpy as np

# Dane biologiczne z ekspresją genów
dane = {
    'Gen': ['GenA', 'GenB', 'GenC', 'GenD'],
    'Proba1': [5.1, 2.3, np.nan, 4.4],
    'Proba2': [3.2, 4.5, 3.9, np.nan],
    'Proba3': [6.3, 5.6, np.nan, 6.6]
}

# Utworzenie DataFrame
df = pd.DataFrame(dane)

print("DataFrame:")
print(df)

# Sprawdzenie brakujących danych
print("Brakujące dane:")
print(df.isnull())

# Usunięcie wierszy z brakującymi danymi
df_bez_nan = df.dropna()

print("DataFrame bez brakujących danych:")
print(df_bez_nan)

# Uzupełnienie brakujących danych średnimi z kolumn
df_uzupelniony = df.fillna(df[['Proba1', 'Proba2', 'Proba3']].mean())

print("DataFrame po uzupełnieniu braków:")
print(df_uzupelniony)

# Wyciągnięcie danych dla genu GenA
genA = df[df['Gen'] == 'GenA']

print("Dane dla genu GenA:")
print(genA)

# Obliczenie średniej ekspresji dla każdej próbki
srednia_ekspresja = df[['Proba1', 'Proba2', 'Proba3']].mean()

print("Średnia ekspresja w próbkach:")
print(srednia_ekspresja)

# Filtrowanie genów z ekspresją w próbie 1 większą niż 4
wysoka_ekspresja = df[df['Proba1'] > 4]

print("Geny o ekspresji w próbie 1 większej niż 4:")
print(wysoka_ekspresja)

# Zapis DataFrame po uzupełnieniu braków do pliku CSV
df_uzupelniony.to_csv("wynik.csv", index=False)

print("Wynikowy DataFrame zapisano do pliku wynik.csv.")
