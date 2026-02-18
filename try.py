try:
    x = 10/0
except ZeroDivisionError:
    print ("Erreur : Impossible de diviser par 0")
finally:
    print("Fin du programme")