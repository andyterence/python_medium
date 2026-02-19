# ==============================================================
# DECLARATION DE LA CLASSE LIVRE
# ==============================================================
class Livre:
    def __init__(self, titre, auteur, annee):
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        
# ==============================================================
# DECLARATION DE LA CLASSE USER
# ==============================================================
class User:
    def __init__(self, nom, prenom, age):
        self.nom = nom
        self.prenom = prenom
        self.age = age
        
# ==============================================================
# FONCTION POUR LA SAUVEGARDE DES LIVRES
# ==============================================================
def sauvegarderLivres(listLivres):
    with open("livres.txt", "w") as file:
        for livre in listLivres:
            file.write(f"{livre.titre},{livre.auteur},{livre.annee} \n")

# ==============================================================
# FONCTION POUR L'AFFICHAGE DES LIVRES
# ==============================================================
def afficherLivres(listLivres):
    if listLivres:
        for i, livre in enumerate(listLivres, 1):
            print(f"{i}. {livre.titre}, {livre.auteur}, {livre.annee}")
    else:
        print("Aucun livre enregistré.")

# ==============================================================
# FONCTION POUR LE CHARGEMENT DES LIVRES
# ==============================================================
def chargerLivres():
    listLivres = []
    try:
        with open("livres.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 3:  # sécurité si ligne malformée
                    titre, auteur, annee = parts
                    livre = Livre(titre, auteur, int(annee))
                    listLivres.append(livre)
    except FileNotFoundError:
        print("Aucun fichier de livres trouvé. La liste est vide.")
    return listLivres

# ==============================================================
# FONCTION POUR LA SUPPRESSION D'UN LIVRE
# ==============================================================
def supprimerLivre(listLivres, titre):
    for livre in listLivres:
        if livre.titre.lower() == titre.lower():
            listLivres.remove(livre)
            sauvegarderLivres(listLivres)
            print(f"Le livre '{titre}' a été supprimé.")
            return
    print(f"Le livre '{titre}' n'a pas été trouvé.")
