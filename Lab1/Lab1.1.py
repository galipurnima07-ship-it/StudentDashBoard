
numbers = [1, 2, 3, 4, 5]
squares = []

for n in numbers:
    squares.append(n * n)

print("Squares using loop:", squares)

squares = [n * n for n in numbers]

print("Squares using comprehension:", squares)


# Example 2, using loop to find even no.

numbers = [1, 2, 3, 4, 5, 6]
even = []

for n in numbers:
    if n % 2 == 0:
        even.append(n)

print("Even numbers using loop:", even)

even = [n for n in numbers if n % 2 == 0]

print("Even numbers using comprehension:", even)