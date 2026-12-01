"""
Python Indentation Example

Indentation is used to group statements into a code block.
Each level is normally written with 4 spaces.
"""

age = 20

# Level 1: the if block
if age >= 18:
    print("You are eligible to vote.")

    # Level 2: this block is inside the if block
    if age >= 21:
        print("You are also eligible to drink in some countries.")
    else:
        print("Check your local age requirements.")

# Level 1: the else block belongs to the if statement above
else:
    print("You are not eligible to vote.")

# This line is outside both the if and else blocks.
print("End of eligibility check.")
