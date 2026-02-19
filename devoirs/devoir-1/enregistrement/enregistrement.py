# ==============================================================
# CLASSE UTILISATEUR
# ==============================================================
class Utilisateur:
    def __init__(self, nom, prenom, age):
        self.nom = nom
        self.prenom = prenom
        self.age = age

# ==============================================================
# FONCTION POUR LA SAUVEGARDE DES PERSONNES
# ==============================================================
def sauvegarderPersonnes(listUser):
    with open("personnes.txt", "w") as file:
        for user in listUser:
            file.write(f"{user.prenom},{user.nom},{user.age} \n")

# ==============================================================
# FONCTION POUR LE CHARGEMENT DES PERSONNES
# ==============================================================
def chargerPersonnes():  # plus de paramètres inutiles
    listUser = []
    try:
        with open("personnes.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 3:  # sécurité si ligne malformée
                    prenom, nom, age = parts
                    user = Utilisateur(nom, prenom, int(age))
                    listUser.append(user)
    except FileNotFoundError:
        print("Aucun fichier de personnes trouvé. La liste est vide.")
    return listUser