#The range function is used to generate a sequence of numbers. It is commonly used in for loops to iterate over a specific range of values. The range function can take one, two, or three arguments: start, stop, and step.
#1. range(stop): Generates numbers from 0 to stop-1.
for x in range(5):
    print(x)
for x in range(5, 10):
    print(x)
for x in range(2, 21):
    if x % 2 == 0:
        print(x)

