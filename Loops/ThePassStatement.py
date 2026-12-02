#The Pass Statement is a null operation; it does nothing when executed. It is used as a placeholder in situations where code is syntactically required but you do not want to execute any code. The pass statement can be used in loops, functions, classes, or any other block of code where a statement is required.
for i in range(5):
    if i == 3:
        pass  # Do nothing when i is equal to 3
    else:
        print(i)  # This will print all numbers except 3