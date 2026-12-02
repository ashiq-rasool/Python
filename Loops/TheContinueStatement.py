#The Continue statement is used to skip the current iteration of a loop and move on to the next iteration. When the continue statement is encountered, the rest of the code inside the loop for that iteration is skipped, and the loop proceeds with the next iteration.
i = 0
for i in range(10):
    if i % 2 == 0:
        continue  # Skip the rest of the loop for even numbers
    print(i)  # This will only print odd numbers