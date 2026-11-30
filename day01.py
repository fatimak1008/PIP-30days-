# example1#
print("Hello, World!")
# version check #
import sys

print(sys.version)
#  Indetation#
if 5 > 2:
    print("Five is greater than two!")
# Global variable #
x = "awesome"


def myfunc():
    x = "fantastic"
    print("Python is " + x)


myfunc()

print("Python is " + x)
#   12345678#

# Add Two Numbers

a = 10
b = 20

sum = a + b

print("Sum:", sum)


#  Swap Two Variables

a = 10
b = 20

a, b = b, a

print("After Swapping:")
print("a =", a)
print("b =", b)


#  Calculate Simple Interest

p = 1000
r = 5
t = 2

si = (p * r * t) / 100

print("Simple Interest:", si)


# Convert Celsius to Fahrenheit

c = 30

f = (c * 9 / 5) + 32

print("Fahrenheit:", f)


#  Find the Area of a Circle

r = 5

area = 3.14 * r * r

print("Area of Circle:", area)


#  Check Positive, Negative, or Zero

num = -5

if num > 0:
    print("Positive Number")

elif num < 0:
    print("Negative Number")

else:
    print("Zero")
