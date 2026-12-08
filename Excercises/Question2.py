#Question2 Demonstate working of id() type() and range() functions in python
#i.id() function returns the unique identifier for an object. It is used to check the memory address of an object. The id() function takes an object as an argument and returns its unique identifier, which is an integer value that represents the memory address where the object is stored.
#Example:
a = 10
b = 10
print("ID of a:", id(a))
print("ID of b:", id(b))
#ii.type()
integerA = 10
floatB = 1.2
print("Type of integerA:", type(integerA))
print("Type of floatB:", type(floatB))
#iii.range()
#The range() function is used to generate a sequence of numbers. It can take one, two, or three arguments: start, stop, and step. The start argument specifies the starting value of the sequence (inclusive), the stop argument specifies the ending value of the sequence (exclusive), and the step argument specifies the increment between each number in the sequence.
for i in range(1, 10, 2):
    print(i)
