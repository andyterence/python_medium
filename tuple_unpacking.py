# TUPLES
# Creations
coordinates = (1, "ok", "olivier")
coordinates2 = ("olivier") #N'est pas un tuple cars, la chaine olivier n'est pas succeder par une virgule. il devient juste une chaine de caractere

print(coordinates)

# ACCEDER AUX ELEMENTS
print(coordinates[1])

# UNPACKING (DECOMPOSITION)
x, y, z = coordinates
print(x)
print(y)
print(z)

# Renvoyer plusierus valeurs d'une fonction
def get_coordonates():
    return 1, 2, 3
x, y, z = get_coordonates()
print(x)
print(y)
print(z)