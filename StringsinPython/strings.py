# Strings are sequence of characters written inside quotes. It can include letters, numbers, symbols and spaces. Python does not have a separate character type.

# A single character is treated as a string of length one.
# Strings are commonly used for text handling and manipulation
from tokenize import String


string1 = "Hello, World!"  # Double quotes
string2 = 'Python is fun.'  # Single quotes
# Triple quotes can be used for multi-line strings or docstrings.
string3 = """This is a multi-line string.
It can span multiple lines."""
#accessing characters in a string using indexing
first_character = string1[0]  # 'H' 
print("First character of string1:", first_character)
#1.String are immutable, meaning once created, their content cannot be changed. Any operation that modifies a string will create a new string.
#*String Slicing: You can extract a portion of a string using slicing. The syntax is string[start:end], where start is the index to begin the slice (inclusive) and end is the index to end the slice (exclusive).
substring = string1[0:5]  # 'Hello'
print("Substring of string1:", substring)
#Looping in strings: You can loop through each character in a string using a for loop.
for char in string2:    
    print(char, end=' ')  # Prints each character in string2 separated by a space

string = "STRING"
for char in string:
    print(char)  # Prints each character in string on a new line

# String Immutability
# Strings are immutable, meaning their values cannot be changed after creation. Any modification to a string creates a new string instead of altering the original one.
s = "aBCDEF"
s = "A" + s[1:]  
print(s)
#deleting a string: You can delete a string variable using the del statement. However, this will remove the reference to the string, and you won't be able to access it afterward.
s = "ABC"
del s
#REPLACING STRINGS
s = "ABCD EF"
s1 = "H" + s[1:]                  
s2 = s.replace("ABC", "abc")  

print(s1)
print(s2)
#Basic String Methods
#1.len(): Returns the length of the string.\
stringHello = "Hello, World!"
print(len(stringHello))  # Output: 13
#tolower(): Converts all characters in the string to lowercase.
print(stringHello.lower())  # Output: hello, world!
#toupper(): Converts all characters in the string to uppercase.
print(stringHello.upper())  # Output: HELLO, WORLD!
#String strip(): Removes leading and trailing whitespace from the string. and replace(): Replaces occurrences of a specified substring with another substring.
s = "   ABC   "
print(s.strip())    

s = "Python is fun"
print(s.replace("fun", "awesome"))
#String Concatenation: You can concatenate (combine) strings using the + operator.
string1 = "Hello"
string2 = "World"
result = string1 + " " + string2  # Concatenates with a space in between
print(result)  # Output: Hello World

#String Repeatition: You can repeat a string multiple times using the * operator.
string = "Hello! "
print(string * 3)  # Output: Hello! Hello! Hello!
#Indexing and Slicing: You can access individual characters in a string using indexing (0-based) and extract substrings using slicing.
string = "Python"
substring = string[0:4]  # Extracts characters from index 0 to 3
print(substring)  # Output: Python
#String Membership: You can check if a substring exists within a string using the in keyword
s = "Python is fun"
print("Python" in s)  # Output: True
print("Java" in s)  # Output: False
#String Slicing with Steps: You can specify a step value in slicing to skip characters.
string = "Python"
substring = string[0:6:2]  # Extracts characters at index 0, 2, and 4
print(substring)  # Output: Pto
#String Formatting: You can format strings using f-strings (formatted string literals) or the format() method.
name = "Alice"
age = 30    
print(f"My name is {name} and I am {age} years old.")  # Using f-string
print("My name is {} and I am {} years old.".format(name, age)) 