with open("users.txt", "w") as file:
    file.write("Andy Doe\n")
    file.write("Terence Doe\n")
    file.write("Allan Doe\n")

with open("users.txt", "r") as file:
    content = file.read()
    print(content)    