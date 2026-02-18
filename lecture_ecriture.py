# LIRE ET ECRIRE DANS UN FICHIER

# LIRE
with open("data.txt", "r") as file:
    content =file.read()
    print(content)
    
# ECRIRE
with open("output.txt", "w") as file:
    file.write("Hello, world !")
    file.write("C'est ca !!!!!!")