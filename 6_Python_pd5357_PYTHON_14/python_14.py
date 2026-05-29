# Import biblioteki NumPy
import numpy as np

# Macierz ekspresji genów
macierz_ekspresji = np.array([
    [5.0, 2.5, 7.0],
    [3.2, 4.0, 6.0],
    [8.1, 9.3, 2.5],
    [4.5, 5.7, 6.9]
])

# Zwiększenie ekspresji o 5%
zwiekszona_ekspresja = macierz_ekspresji * 1.05

# Wyświetlenie wyników
print("Ekspresja zwiększona o 5%:")
print(zwiekszona_ekspresja)

# Obliczenie średniej ekspresji dla każdego genu
srednia_genow = np.mean(macierz_ekspresji, axis=1)

# Wyświetlenie średnich
print("Średnia ekspresja dla każdego genu:")
print(srednia_genow)

# Obliczenie sumy ekspresji dla każdej próbki
suma_probek = np.sum(macierz_ekspresji, axis=0)

# Wyświetlenie sum
print("Suma ekspresji dla każdej próbki:")
print(suma_probek)

# Macierz z brakującymi danymi
macierz_braki = np.array([
    [5.0, 2.5, np.nan],
    [3.2, np.nan, 6.0],
    [8.1, 9.3, 2.5],
    [4.5, 5.7, 6.9]
])

# Obliczenie średniej z pominięciem NaN
srednia_bez_nan = np.nanmean(macierz_braki, axis=1)

# Wyświetlenie wyników
print("Średnia ekspresja z pominięciem NaN:")
print(srednia_bez_nan)

