##----------FUNCTIONS----------##

def greet():
    print("Hello! Welcome to my developer journey.")

greet()

def greet_user(name):
    print("Hello, " + name + "! Welcome to my developer journey.")

greet_user("Sam")
greet_user("Alex")

##----------Multiple Parameters----------##

def add_numbers(a, b):
    print(a + b)

add_numbers(5, 10)
add_numbers(20, 30)

##----------Default Parameters----------##

def greet(name="User"):
    print("Hello, " + name + "! Welcome to my developer journey.")

greet()
greet("Sam")


def calculate_total(price, quantity):
    total = price * quantity
    print("Total:", total)

calculate_total(100, 3)
calculate_total(250, 2)

def calculate_salary(monthly_salary, bonus=0):
    total_salary = monthly_salary * 12 + bonus
    print(total_salary)

calculate_salary(13000, 500)
calculate_salary(1000)

##----------------RETURN--------------

def add(a, b):
    return a + b

result = add(10, 20)
print(result)

final_result = result * 2
print(final_result)

##------------FUNCTION CALCULATOR---------------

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

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operation = input("Choose +, -, *, /: ")

if operation == "+":
    result = add(num1, num2)

elif operation == "-":
    result = subtract(num1, num2)

elif operation == "*":
    result = multiply(num1, num2)

elif operation == "/":
    result = divide(num1, num2)

else:
    result = "Invalid operation"

print("Result:", result)