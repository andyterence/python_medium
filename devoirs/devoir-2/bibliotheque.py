# ===============================================
# IMPORTER LE MODULE DE GESTION DES LIVRES DEPUIS GESTION_LIVRES
# ===============================================
from gestion_livres.gestion_livre import Livre, User, sauvegarderLivres, afficherLivres, supprimerLivre, chargerLivres

# =============================================
# LISTE DES LIVRES
# =============================================
listLivres = chargerLivres()

# =============================================
# MENU DE LA BIBLIOTHEQUE
# =============================================
def menuBibliotheque():
    print("\n=== MENU DE LA BIBLIOTHEQUE ===")
    print("\n1. Ajouter un livre")
    print("2. Afficher tous les livres")
    print("3. Rechercher un livre")
    print("4. Supprimer un livre")
    print("5. Quitter")
    
    choix = input("\nVeuillez choisir une option (1-5) : \t").strip()
    return choix


# COMMENCER PAR AFFICHER LE MENU DE LA BIBLIOTHEQUE
menuBibliotheque()

# =============================================
# ENREGISTREMENT D'UN LIVRE
# =============================================
print("\n=== ENREGISTREMENT D'UN LIVRE ===")
for i in range(10000):
    print(f"=== LIVRE {i+1} ===")
    titre = input("\nEntrer le titre du livre: \t").strip()
    auteur = input("\nEntrer l'auteur du livre: \t").strip()
    while True:
        try:
            annee = int(input("\nEntrer l'année de publication : \t"))
            if annee < 0:
                print("L'année ne peut pas être négative")
                continue
            break
        except ValueError:
            print("Erreur : Veuillez entrer un nombre entier\t")

    livre = Livre(titre, auteur, annee)
    listLivres.append(livre)
    sauvegarderLivres(listLivres)

    print("*" * 100)
    print(f"Le titre du livre est {livre.titre}\n")
    print(f"L'auteur du livre est {livre.auteur}\n")
    print(f"Le livre a été publié en {livre.annee}\n")
    print("*" * 100)

    ajoutLivre = input("\nVoulez-vous ajouter un autre livre ? (o/n) : ").strip()
    if ajoutLivre.lower() != 'o':
        break

# =============================================
# MENU PRINCIPAL (boucle séparée)
# =============================================
while True:
    choix = menuBibliotheque()

    if choix == "1":
        # Ajouter un livre
        titre = input("\nEntrer le titre du livre: \t").strip()
        auteur = input("\nEntrer l'auteur du livre: \t").strip()
        while True:
            try:
                annee = int(input("\nEntrer l'année de publication : \t"))
                if annee < 0:
                    print("L'année ne peut pas être négative")
                    continue
                break
            except ValueError:
                print("Erreur : Veuillez entrer un nombre entier\t")
        livre = Livre(titre, auteur, annee)
        listLivres.append(livre)
        sauvegarderLivres(listLivres)
        print(f"\nLivre '{titre}' ajouté avec succès !")

    elif choix == "2":
        afficherLivres(listLivres)

    elif choix == "3":
        rechercheLivre = input("Entrez une information du livre à rechercher : ").strip()
        livreTrouve = False
        for livre in listLivres:
            if (rechercheLivre.lower() in livre.titre.lower() or
                rechercheLivre.lower() in livre.auteur.lower() or
                rechercheLivre == str(livre.annee)):
                print("=" * 50)
                print(f"Trouvé : {livre.titre}, {livre.auteur}, {livre.annee}")
                print("=" * 50)
                livreTrouve = True
        if not livreTrouve:
            print("Aucun livre trouvé.")

    elif choix == "4":
        titreASupprimer = input("Entrez le titre du livre à supprimer : ").strip().lower()
        supprimerLivre(listLivres, titreASupprimer)

    elif choix == "5":
        print("Merci d'avoir utilisé la bibliothèque. Au revoir!")
        break