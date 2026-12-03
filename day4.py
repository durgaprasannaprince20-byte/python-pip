def greet():
    print("Hello, Welcome to Python!")

greet()

def greet(name):
    print("Hello", name)

greet("Durga")

def add(a, b):
    return a + b

result = add(10, 20)

print(result)

def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Durga")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

result = list(map(lambda x: x * 2, numbers))

print(result)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = list(filter(lambda x: x % 2 == 0, numbers))
print(result)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = list(map(lambda x: x * 2, filter(lambda x: x % 2 == 0, numbers)))
print(result)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

print("Addition:", add(10, 5))
print("Subtraction:", subtract(10, 5))
print("Multiplication:", multiply(10, 5))
print("Division:", divide(10, 5))

