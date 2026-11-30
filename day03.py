# ==========================================
# LISTS - 4 PROGRAMS
# ==========================================

# Program 1: Display list elements
fruits = ["Apple", "Banana", "Mango"]

for fruit in fruits:
    print(fruit)


# Program 2: Add and remove elements
numbers = [10, 20, 30, 40]

numbers.append(50)
numbers.remove(20)

print("Updated list:", numbers)


# Program 3: Find the largest number
numbers = [10, 45, 23, 89, 12]

print("Largest number:", max(numbers))


# Program 4: Calculate sum of list elements
numbers = [10, 20, 30, 40]

print("Total:", sum(numbers))


# ==========================================
# SETS - 4 PROGRAMS
# ==========================================

# Program 1: Remove duplicates
numbers = [10, 20, 10, 30, 20, 40]

unique_numbers = set(numbers)

print("Unique values:", unique_numbers)


# Program 2: Add and remove elements
fruits = {"Apple", "Banana", "Mango"}

fruits.add("Orange")
fruits.remove("Banana")

print("Updated set:", fruits)


# Program 3: Union of two sets
set1 = {1, 2, 3}
set2 = {3, 4, 5}

print("Union:", set1.union(set2))


# Program 4: Intersection of two sets
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5}

print("Intersection:", set1.intersection(set2))


# ==========================================
# DICTIONARIES - 4 PROGRAMS
# ==========================================

# Program 1: Display dictionary values
student = {
    "name": "Pranav",
    "age": 22,
    "course": "Python"
}

print("Student details:", student)


# Program 2: Add and update values
student = {"name": "Pranav", "age": 22}

student["course"] = "Python"
student["age"] = 23

print("Updated dictionary:", student)


# Program 3: Iterate through dictionary
student = {
    "name": "Pranav",
    "age": 22,
    "course": "Python"
}

for key, value in student.items():
    print(key, ":", value)


# Program 4: Check whether a key exists
student = {
    "name": "Pranav",
    "age": 22,
    "course": "Python"
}

key = input("Enter a key: ")

if key in student:
    print("Key exists")
    print("Value:", student[key])
else:
    print("Key not found")