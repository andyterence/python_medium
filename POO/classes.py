class User :
    def __init__(self, n, v):
        self.name = n
        self.age = v
        
    def greet(self):
        print(f"Bonjour {self.name}")
        
user1 = User("Alice", 25)
user1.greet()

user2 = User(n="Terence", v=30)
user2.greet()