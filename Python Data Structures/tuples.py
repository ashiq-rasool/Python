#Tuple is a immutable data type in Python. It is similar to a list, but unlike lists, tuples cannot be changed after they are created. Tuples are defined by enclosing elements in parentheses () and separating them with commas.
#Tuples are used to store multiple items in a single variable. Tuples are created using
tuple1 = ('History','Maths','Physics','CompSci')
tuple2 = tuple1
print(tuple1) # Printing the tuple
print(tuple2) # Printing the length of the tuple
# if we try to append remove or change the elements of a tuple, we will get an error. For example, if we try to append an element to a tuple, we will get an AttributeError. Similarly, if we try to remove an element from a tuple, we will get a TypeError. we cant

tuple1.append('Art') # This will raise an AttributeError
tuple1[1] = 'Biology' # This will raise a TypeError
#other than insert remove or alteration methods everything is same
