# ==========================================
# ERROR HANDLING - 4 PROGRAMS
# ==========================================

# Program 1: Handle division by zero
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Result:", a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")


# Program 2: Handle invalid input
try:
    num = int(input("\nEnter a number: "))
    print("Number:", num)

except ValueError:
    print("Please enter a valid number")


# Program 3: Handle multiple exceptions
try:
    num = int(input("\nEnter a number: "))
    result = 100 / num
    print("Result:", result)

except ValueError:
    print("Invalid input")

except ZeroDivisionError:
    print("Cannot divide by zero")


# Program 4: Use try, except, else and finally
try:
    num = int(input("\nEnter a number: "))
    print("Number:", num)

except ValueError:
    print("Invalid input")

else:
    print("Program executed successfully")

finally:
    print("Execution completed")


# ==========================================
# MODULES AND PACKAGES - 4 PROGRAMS
# ==========================================

# Program 1: Use math module
import math

num = 25

print("Square root:", math.sqrt(num))
print("Factorial:", math.factorial(5))


# Program 2: Use random module
import random

num = random.randint(1, 10)

print("Random number:", num)


# Program 3: Import specific functions
from math import pow, sqrt

print("Power:", pow(2, 3))
print("Square root:", sqrt(64))


# Program 4: Use a custom module
# Create a separate file named mymodule.py
# Inside mymodule.py write:

# def greet():
#     print("Hello, welcome to Python!")

# In another Python file write:

# import mymodule
# mymodule.greet()