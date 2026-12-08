#Question6: Demonstration of For Loop
#i. For Loop
i = 0
for i in range(5):
    print("Iteration:", i)
#ii. While Loop
j = 0
while j < 5:
    print("Iteration:", j)
    j += 1
#iii.Break Continue Pass
for k in range(5):
    if k == 2:
        print("Breaking the loop at iteration:", k)
        break  # Exit the loop when k is 2
    elif k == 3:
        print("Continuing to next iteration at:", k)
        continue  # Skip the rest of the loop when k is 3
    else:
        print("Iteration:", k)

        if k == 4:
            print("Pass statement executed at iteration:", k)
            pass  # Pass statement does nothing, just a placeholder