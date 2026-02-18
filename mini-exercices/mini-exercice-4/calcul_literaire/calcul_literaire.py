# FONCTION POUR COMPTER LE NOMBRE DE VOYELLES DANS UNE PHRASE SAISIE PAR L'UTILISATEUR
def  nbrVoyelles(text: str):
    nbr = 0
    for i in range(len(text)):
        if text[i].lower() in "aeiouy":
            nbr += 1
    return nbr

# FONCTION POUR COMPTER LE NOMBRE DE CONSONNES DANS UNE PHRASE SAISIE PAR L'UTILISATEUR
def  nbrConsonnes(text: str):
    nbr = 0
    for i in range(len(text)):
        if text[i].lower() in "bcdfghjklmnpqrstvwxz":
            nbr += 1
    return nbr

# FONCTION POUR COMPTER LES CARACTÈRES
def nbrCaracteres(text: str):
    return len(text)
            
# FONCTION POUR CONVERTIR EN MINISCULE UNE PHRASE SAISIE PAR L'UTILISATEUR
def  convertionMin(text: str):
    return text.lower()
    
# FONCTION POUR CONVERTIR EN MAJUSCULE UNE PHRASE SAISIE PAR L'UTILISATEUR
def  convertionMaj(text: str):
    return text.upper()

# FONCTION POUR COMPTER LE NOMBRE DE MOT DANS UNE PHRASE SAISIE PAR L'UTILISATEUR
def  nbrMots(text: str):
    return len(text.split())