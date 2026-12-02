#Bitwise Operators
# Bitwise operators are used to compare (binary) numbers. Python has the following bitwise
#Bitwise AND: a & b
a = 10
b = 5
#Binary Multiplication of 10 and 5 is 0b1010 & 0b0101 = 0b0000
andOperation = a & b
print("Bitwise AND of", a, "and", b, "is:", andOperation)

#Bitwise OR: a | b
orOperation = a | b
#Binary Addition of 10 and 5 is 0b1010 | 0b0101 = 0b1111
print("Bitwise OR of", a, "and", b, "is:", orOperation)

#Bitwise XOR: a ^ b : a ^ b is the bitwise XOR operator. It returns 1 if the bits are different, and 0 if they are the same.
xorOperation = a ^ b    
#Binary XOR of 10 and 5 is 0b1010 ^ 0b0101 = 0b1111
print("Bitwise XOR of", a, "and", b, "is:", xorOperation)
#Bitwise NOT: ~a : a is the bitwise NOT operator. It returns the complement of the number.
notOperation = ~a
#Binary NOT of 10 is ~0b1010 = 0b0101
print("Bitwise NOT of", a, "is:", notOperation)
#Bitwise Left Shift: a << b : a << b is the bitwise left shift operator. It shifts the bits of a to the left by b positions.
leftShiftOperation = a << 2 
#Binary Left Shift of 10 is 0b1010 << 2 = 0b101000
print("Bitwise Left Shift of", a, "by 2 positions is:", leftShiftOperation)
#Bitwise Right Shift: a >> b : a >> b is the bitwise right shift operator. It shifts the bits of a to the right by b positions.
rightShiftOperation = a >> 2
#Binary Right Shift of 10 is 0b1010 >> 2 = 0b0010
print("Bitwise Right Shift of", a, "by 2 positions is:", rightShiftOperation)
