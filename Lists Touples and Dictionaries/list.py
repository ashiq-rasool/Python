#Lists are used to store multiple items in a single variable. Lists are created using square brackets [] and can contain elements of different data types. Lists are mutable, meaning that their elements can be changed after they are created.
#they are mutable ordered collection of items. They are defined by enclosing a comma-separated sequence of items in square brackets [].
courses = ['History','Maths','Physics','CompSci']
# Defining a list ^
print(courses) # Printing the list
print(len(courses)) # Printing the length of the list
#accessing the list
print(courses[0]) # Printing the first element of the list
print(courses[-1]) # Printing the last element of the list
print(courses[0:2]) # Printing the first two elements of the list
#2nd is excluded but 1st is included
print(courses[2:]) # Printing the elements from index 2 to the end of the list
print(courses[:2]) # Printing the elements from the start of the list to index 2
#Slicing the list ^

#Methods of list
courses.append('Art') # Adding an element to the end of the list
print(courses) # Printing the list after adding an element
courses.insert(0,'Education') # Adding an element at a specific index
print(courses) # Printing the list after adding an element at a specific index
courses.remove('Maths') # Removing an element from the list
print(courses) # Printing the list after removing an element
courses.pop() # Removing the last element from the list
print(courses) # Printing the list after removing the last element
courses.sort() # Sorting the list in ascending order
print(courses) # Printing the sorted list
courses.reverse() # Reversing the list
print(courses) # Printing the reversed list
courser2 = ['IT','Business']

courses.extend(courser2) # Adding multiple elements to the list
print(courses) # Printing the list after adding multiple elements
courses.clear() # Clearing the list

print(courses) # Printing the list after clearing it

#sorting of list
nums = [1,5,2,4,3]
nums.sort() # Sorting the list in ascending order
print(nums) # Printing the sorted list
abc = ['a','c','b','e','d']
abc.sort() # Sorting the list in ascending order
print(abc) # Printing the sorted list
#descending order
nums.sort(reverse=True) # Sorting the list in descending order
print(nums) # Printing the sorted list in descending order
#without altering the original list
nums2 = [1,5,2,4,3]
sorted_nums = sorted(nums2)
print(sorted_nums) # Printing the sorted list without altering the original list
print(nums2) # Printing the original list to show it is unchanged

#MIN

nums3 = [1,5,2,4,3]
print(min(nums3)) # Printing the minimum value in the list
print(max(nums3)) # Printing the maximum value in the list
print(sum(nums3)) # Printing the sum of the values in the list

#finding the index of an element in the list
courses = ['History','Maths','Physics','CompSci']
print(courses.index('Maths')) # Printing the index of an element in the list

#finding the number of occurrences of an element in the list
courses = ['History','Maths','Physics','CompSci','Maths']
print(courses.count('Maths')) # Printing the number of occurrences of an element in the list

#chwecking if an element is in the list
courses = ['History','Maths','Physics','CompSci']
print('Maths' in courses) # Checking if an element is in the list

#enumerate function
courses = ['History','Maths','Physics','CompSci']
for index, course in enumerate(courses, start=0): # Using the enumerate function to get the index and value of each element in the list
    print(index, course) # Printing the index and value of each element in the list

#conversion of list to string
courses = ['History','Maths','Physics','CompSci']
course_str = ', '.join(courses) # Converting the list to a string
print(course_str) # Printing the string
newlist = course_str.split(' - ') # Converting the string back to a list
print(newlist) # Printing the new list