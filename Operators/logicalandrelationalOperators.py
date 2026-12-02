# Python Logical Operators
# Logical operators are used to combine conditional statements. Python has three logical operators:

# and - Returns True if both statements are true
# or - Returns True if one of the statements is true
# not - Reverses the result, returns False if the result is true

#Case 1 and
age = 18
isAdult = True

if age > 18 and isAdult:
    print("You are an adult and older than 18.")
else:
    print("You are either not an adult or not older than 18.")


#Case 2 OR

if age > 18 or isAdult:
    print("You are either an adult or older than 18.") 
else:
    print("You are neither an adult nor older than 18.")

#Case 3 NOT
if not isAdult:
    print("You are not an adult.")

#Relational Operators
# Relational operators are used to compare values. Python has the following relational operators:
#1. Equals: a == b
#2. Not Equals: a != b
#3. Less than: a < b
#4. Less than or equal to: a <= b
#5. Greater than: a > b
#6. Greater than or equal to: a >= b
