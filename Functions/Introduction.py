#Functions in python are defined using the def keyword, followed by the function name and parentheses. Functions can take parameters, perform operations, and return values. They help in organizing code into reusable blocks.
#Basic Example of a function:
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
sum = a + b
def add_numbers(x, y):
    return x + y
result = add_numbers(a, b)
print("The sum of", a, "and", b, "is:", result)