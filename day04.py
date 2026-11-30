# ==========================================
# STRINGS - 4 PROGRAMS
# ==========================================

# Program 1: Convert a string to uppercase and lowercase
text = input("Enter a string: ")

print("Uppercase:", text.upper())
print("Lowercase:", text.lower())


# Program 2: Reverse a string
text = input("\nEnter a string to reverse: ")

reverse = text[::-1]

print("Reversed string:", reverse)


# Program 3: Count vowels in a string
text = input("\nEnter a string: ")
count = 0

for ch in text.lower():
    if ch in "aeiou":
        count += 1

print("Number of vowels:", count)


# Program 4: Check whether a string is palindrome
text = input("\nEnter a string: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")


# ==========================================
# TUPLES - 4 PROGRAMS
# ==========================================

# Program 1: Create and print a tuple
fruits = ("Apple", "Banana", "Mango", "Orange")

print("Tuple:", fruits)
for fruit in fruits:
    print(fruit)


# Program 2: Access tuple elements
numbers = (10, 20, 30, 40, 50)

print("First element:", numbers[0])
print("Last element:", numbers[-1])


# Program 3: Count elements in a tuple
numbers = (10, 20, 10, 30, 10, 40)

print("Count of 10:", numbers.count(10))


# Program 4: Find the maximum and minimum values
numbers = (10, 25, 5, 40, 15)

print("Maximum:", max(numbers))
print("Minimum:", min(numbers))