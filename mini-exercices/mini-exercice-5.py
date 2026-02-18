class Car:
    def __init__(self, marque, modele):
        self.marque = marque
        self.modele = modele
        
    def greet(self):
        print(f"Cette voiture est une {self.marque} de modele {self.modele}")
        
    start = lambda self: print("La voiture démarre !")
    
    