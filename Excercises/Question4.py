#This function demonstrates type conversion in Python. It takes a string input and converts it to different data types: integer, float, complex, and boolean.
inp = input("Enter a number: ")
# Convert the input string to an integer
intVal = int(inp)
# Convert the input string to a float
floatVal = float(inp)
# Convert the input string to a complex number
complexVal = complex(inp)
# Convert the input string to a boolean
boolVal = bool(int(inp))  # Convert to boolean based on integer value (0 is False, non-zero is True)
print("Integer value:", intVal) 
print("Float value:", floatVal)
print("Complex value:", complexVal)
print("Boolean value:", boolVal)