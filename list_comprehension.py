# LIST COMPREHENSION
numbers = [1, 2, 3, 4, 5]
square = [n * n for n in numbers]
print(square)

# CONDITION DASN LIST COMPREHENSION
even_numbers = [n for n in numbers if n % 2 == 0]
print(even_numbers)