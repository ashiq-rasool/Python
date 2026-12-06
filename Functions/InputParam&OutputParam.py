# Input Parameters and Output Parameters

# Input parameters receive values when the function is called.
def add(a, b):
    return a + b

# The return value is the output of the function.
result = add(10, 20)
print("Output:", result)


# A function can also modify a mutable input and act as an output.
# This is useful, but returning a value is usually better in Python.
def add_ten(numbers):
    numbers[0] = numbers[0] + 10

values = [5]
add_ten(values)
print("Modified output:", values[0])