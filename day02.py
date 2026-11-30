#program 1
# Create a tuple containing numbers
numbers = (10, 15, 20, 25, 30)

# Initialize a variable to count even numbers with 0
even_count = 0

# Initialize a variable to count odd numbers with 0
odd_count = 0

# Loop through each number in the tuple
for num in numbers:

    # Check whether the number is divisible by 2
    # If the remainder is 0, the number is even
    if num % 2 == 0:

        # Increase the even_count by 1
        even_count += 1

    # If the number is not even, execute the else block
    else:

        # Increase the odd_count by 1
        odd_count += 1

# Display the total count of even numbers
print("Even numbers:", even_count)

# Display the total count of odd numbers
print("Odd numbers:", odd_count)

#program 2

# Define a function named remove_duplicates
# numbers is the parameter that receives the list
def remove_duplicates(numbers):

    # Convert the list into a set to remove duplicate values
    # Convert the set back into a list
    # Return the final list
    return list(set(numbers))


# Create a list containing duplicate numbers
numbers = [10, 20, 10, 30, 20, 40]

# Call the function and pass the numbers list as an argument
# Store the returned result in the result variable
result = remove_duplicates(numbers)

# Display the final list without duplicate values
print(result)

#program 3

# Define a function named check_numbers
# numbers is the parameter that receives a collection of numbers
def check_numbers(numbers):

    # Iterate through each number in the numbers collection
    for num in numbers:

        # Check whether the current number is divisible by 2
        # If the remainder is 0, the number is even
        if num % 2 == 0:

            # Print the current number followed by "is Even"
            print(num, "is Even")

        # If the number is not even, execute the else block
        else:

            # Print the current number followed by "is Odd"
            print(num, "is Odd")


# Create a list containing numbers
numbers = [10, 15, 20, 25, 30]

# Call the check_numbers function
# Pass the numbers list as an argument to the function
check_numbers(numbers)