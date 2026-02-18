import calcul_literaire.calcul_literaire as calcul

with open("calcul_literaire.txt", "w") as file:
    file.write("Andy Doe\n")
    
# with open("calcul_literaire.txt", "r") as file: 
#     text = file.read()
#     print(calcul.calcul_literaire(text))

    # MENU D'OPTIONS
print("\n=== QUE VOULEZ-VOUS FAIRE ? ===")
print("1. Compter le nombre de voyelle dans ma phrase")
print("2. Compter le nombre de consonnes dans ma phrase")
print("3. Compter le nombre de caracteres dans ma phrase")
print("4. Convertir ma phrase en miniscule")
print("5. Conertir ma phrase en majuscule")
print("6. Compter le nombre de mot de ma phrase")
print("7. Quitter le programme")

choix = input("\nVotre choix : ").strip()

with open("calcul_literaire.txt", "r") as file:
    text = file.read()
    if choix == "1":
        print(f"Le nombre de voyelles dans votre phrase est : {calcul.nbrVoyelles(text)}")
    elif choix == "2":
        print(f"Le nombre de consonnes dans votre phrase est : {calcul.nbrConsonnes(text)}")
    elif choix == "3":
        print(f"Le nombre de caracteres dans votre phrase est : {calcul.nbrCaracteres(text)}")
    elif choix == "4":
        print(f"Votre phrase en miniscule est : {calcul.convertionMin(text)}")
    elif choix == "5":
        print(f"Votre phrase en majuscule est : {calcul.convertionMaj(text)}")
    elif choix == "6":
        print(f"Le nombre de mot dans votre phrase est : {calcul.nbrMots(text)}")
    elif choix == "7":
        print("Merci d'avoir utilisé notre programme ! Au revoir !")
    else:
        print("Choix invalide. Veuillez réessayer.")