# Python supports the usual logical conditions from mathematics:

# Equals: a == b
# Not Equals: a != b
# Less than: a < b
# Less than or equal to: a <= b
# Greater than: a > b
# Greater than or equal to: a >= b
# These conditions can be used in several ways, most commonly in "if statements" and loops.

# An "if - else statement" is written by using the if keyword.
age = 18
if age > 18:
    print("You are older than 18.")
else:
    print("You are not older than 18.")
#Using Variables in Conditions
isChecked = True
if isChecked:
    print("The checkbox is checked.")
#elif Statements
if age < 18:
    print("You are a minor.")
elif age == 18:
    print("You are exactly 18.")
else:
    print("You are older than 18.")

#Shorthand If
if age > 18: print("You are older than 18.")