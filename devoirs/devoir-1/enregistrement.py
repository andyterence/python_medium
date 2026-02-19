# Tu importes aussi Utilisateur depuis le module
from enregistrement.enregistrement import chargerPersonnes, sauvegarderPersonnes, Utilisateur
# ===============================================
# LISTE DES PERSONNES
# ===============================================
listUser = []

# ===============================================
# APPEL DE LA FONCTION DE CHARGEMENT DES PERSONNES
# ===============================================
listUser = chargerPersonnes()
# ===============================================
# ENREGISTREMENT DES PERSONNES
# ===============================================
for i in range(10000):
    print(f"=== PERSONNE {i+1} === ")
    name = input("Entrer votre nom: \t").strip()
    prenom = input("Entrer votre prenom: ").strip()
    
    # VALIDATION DE L'AGE
    while True:
        try:
            age = int(input("Veuillez entrer votre age : \t"))
            if age < 0:
                print("L'age ne peut pas etre negatif")
                continue
            break
        except ValueError:
                print("Erreur : Veuillez entrer un nombre entier\t")
    

    # AJOUT DE L'UTILISATEUR DANS LA LISTE DES UTILISATEURS
    user = Utilisateur(name, prenom, age)
    listUser.append(user)
    sauvegarderPersonnes(listUser)
    
    # AFFICHAGE DU NOM, PRENOM ET AGE
    print("*" * 100)
    print(f"Votre nom est {user.nom}")
    print(f"Votre prenom est {user.prenom}")
    print(f"Vous avez {user.age} ans")
    print("*" * 100)
    
    # DEMANDER SI ON VEUT CONTINUER
    ajoutPersonne = input("\nVoulez-vous ajouter une autre personne ? (o/n) : ").strip()
    if ajoutPersonne.lower() != 'o':
        break
    
# ====================================================
# MENU PRINCIPAL
# ====================================================
while True:
    # AFFICHER TOUTES LES PERSONNES ENREGISTREES
    print("\n\n" + "=" * 100)
    print("=== LISTE DE TOUTES LES PERSONNES ===")
    print("=" * 100)
    if listUser:
        for i, user in enumerate(listUser, 1):
            print(f"{i}. {user.prenom}, {user.nom}, {user.age} ans")
            
    else:
        print("Aucune personne enregistrée")
    print("=" * 100)
    
    # MENU D'OPTIONS
    print("\n=== QUE VOULEZ-VOUS FAIRE ? ===")
    print("1. Rechercher et modifier une personne")
    print("2. Supprimer une personne")
    print("3. Ajouter une nouvelle personne")
    print("4. Afficher les personnes")
    print("5. Quitter le programme")
    
    choix = input("\nVotre choix : ").strip()
    
     # .............................................OPTION 1 : RECHERCHER ET MODIFIER..............................................
    if choix == "1":
        if not listUser:
            print("\nAucune personne dans la liste")
            continue
        
        recherchePersonne = input("\nQui recherchez-vous ? : ").strip()
        
        # CHERCHER LA PERSONNE DANS LA LISTE
        personneTrouvee = False
        
        for user in listUser:
            if user.prenom.lower().strip() == recherchePersonne.lower().strip() or user.nom.lower().strip() == recherchePersonne.lower().strip():
                personneTrouvee = True
                
                # AFFICHER LES INFOS ACTUELLES
                print(f"\nPersonne trouvée !")
                print("=" * 80)
                print(f"Nom : {user.nom}")
                print(f"Prénom : {user.prenom}")
                print(f"Âge : {user.age} ans")
                print("=" * 80)
            
                # DEMANDE DE NOUVELLES INFORMATIONS
                print("\n--- Modification des informations ---")

                # NOUVEAU NOM
                newName = input("\nVoulez-vous remplacer son nom ? (o/n) : ").strip()
                if newName.lower() == 'o':
                    nouveauNom = input(f"Nouveau nom : ").strip()
                    if nouveauNom:
                        user.nom = nouveauNom
                        print(f"Nom modifié en : {nouveauNom}")
                
                # NOUVEAU PRENOM
                newSurname = input("\nVoulez-vous remplacer son prenom ? (o/n) : ").strip()
                if newSurname.lower() == 'o':
                    nouveauPrenom = input(f"Nouveau prenom : ").strip()
                    if nouveauPrenom:
                        user.prenom = nouveauPrenom
                        print(f"Prénom modifié en : {nouveauPrenom}")
                
                # NOUVEL AGE
                newOld = input("\nVoulez-vous remplacer son age ? (o/n) : ").strip()
                if newOld.lower() == 'o':
                    while True:
                        try:
                            nouvelAge = int(input(f"Nouvel age : "))
                            if nouvelAge < 0:
                                print("L'age ne peut pas etre negatif")
                                continue
                            user.age = nouvelAge
                            print(f"Âge modifié en : {nouvelAge}")
                            break
                        except ValueError:
                            print("Veuillez entrer un nombre entier valide")
                
                # AFFICHER LE NOUVEAU PROFIL
                print("\n" + "=" * 80)
                print(" INFORMATIONS MISES À JOUR AVEC SUCCÈS !")
                print(f"Nouveau profil : {user.prenom}, {user.nom}, {user.age} ans")
                print("=" * 80)
                sauvegarderPersonnes(listUser)
                break
        
        if not personneTrouvee:
            print("\n Personne non trouvée")
    
    # .....................................OPTION 2 : SUPPRIMER UNE PERSONNE........................................
    elif choix == "2":
        if not listUser:
            print("\n Aucune personne à supprimer")
            continue
        
        print("\n=== SUPPRESSION D'UNE PERSONNE ===")
        
        # Afficher la liste avec numéros
        for i, user in enumerate(listUser, 1):
            print(f"{i}. {user.prenom}, {user.nom}, {user.age} ans")
        
        try:
            numero = int(input("\nNuméro de la personne à supprimer : "))
            
            if 1 <= numero <= len(listUser):
                user = listUser[numero - 1]
                
                # Confirmation
                print(f"\n Vous allez supprimer : {user.prenom} {user.nom}, {user.age} ans")
                
                confirmation = input("Êtes-vous sûr ? (o/n) : ").strip()
                
                if confirmation.lower() == 'o':
                    listUser.pop(numero - 1)
                    sauvegarderPersonnes(listUser)
                    print(f"\n{user.prenom} {user.nom} a été supprimé(e) définitivement")
                else:
                    print("\nSuppression annulée")
            else:
                print("\nNuméro invalide")
        
        except ValueError:
            print("\nVeuillez entrer un numéro valide")
    
    # ........................OPTION 3 : AJOUTER UNE NOUVELLE PERSONNE........................................
    elif choix == "3":
        print("\n=== AJOUTER UNE NOUVELLE PERSONNE ===")
        
        # DEMANDER LE NOM ET PRENOM
        nom = input("Nom : \n").strip()
        prenom = input("Prénom : \n").strip()
        
        # CONDITION SUR L'AGE
        while True:
            try:
                age = int(input("Âge : \n"))
                if age < 0:
                    print("L'age ne peut pas etre negatif")
                    continue
                break
            except ValueError:
                print("Erreur : Veuillez entrer un nombre entier\n")
        # AJOUTER A LA LISTE
        user = Utilisateur(nom, prenom, age)
        listUser.append(user)
        sauvegarderPersonnes(listUser)
        
        print(f"\n {user.prenom}, {user.nom}, {user.age} ans a été ajouté(e) avec succès !")
        
    # ......................................OPTION 4 : AFFICHER LES PERSONNAGES.....................................
    elif choix == "4":
        print("\n=== LISTE DE TOUTES LES PERSONNES ===")
        if listUser:
            for i, user in enumerate(listUser, 1):
                print(f"{i}. {user.prenom} {user.nom}, {user.age} ans")
        else:
            print("Aucune personne enregistrée")
        print("=" * 100)
        print("\nAu revoir !")
    
    # ................................................OPTION 5 : QUITTER...............................................
    elif choix == "5":
        print("\n" + "=" * 100)
        print("MERCI D'AVOIR UTILISÉ NOTRE PROGRAMME !")
        print("=" * 100)
        print("\n=== LISTE FINALE DE TOUTES LES PERSONNES ===")
        if listUser:
            for i, user in enumerate(listUser, 1):
                print(f"{i}. {user.prenom} {user.nom}, {user.age} ans")
        else:
            print("Aucune personne enregistrée")
        print("=" * 100)
        print("\nAu revoir !")
        break
    
    # .........................................................CHOIX INVALIDE..................................................
    else:
        print("\n Choix invalide. Veuillez choisir entre 1, 2, 3 ou 4")