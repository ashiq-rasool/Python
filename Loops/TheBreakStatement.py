#the break statement is used to exit a loop prematurely, before the loop condition becomes false. When the break statement is encountered, the loop terminates immediately, and the program continues with the next statement after the loop.
i = 0
while i < 10:
    if i == 5:
        break  # Exit the loop when i is equal to 5
    print(i)
    i += 1
    