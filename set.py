# SET
# Creer un set
s = set() #Set vide
s1 = set({"spam","eggs","knight","ham"}) #Creer un tuple
s1 = set(("spam","eggs","knight","ham")) #Creer une liste

# Acceder a des elements a un set
"spam" in s1
s1.discard("eggs")

# Ajouter des elements a un set
s.add("spam")
s.add("eggs")
s.add("knight")

# Supprimer des elements d'un set
s.remove("eggs") #Renvoie une alerte s'il ne trouve pas l'element
print(s)
# s.discard("eggs") #Ne renvoie aucune alerte
s.discard("spam")
s.discard("knight")
# s.remove("eggs")