cs_set = {2,3,4,5,6,7,8,9,10,10,5}
#inordered collection of unique elements
print(cs_set) # Printing the set
cs_set.add(11) # Adding an element to the set
print(cs_set) # Printing the set after adding an element
cs_set.remove(11) # Removing an element from the set
print(cs_set) # Printing the set after removing an element
cs_set.discard(11) # Removing an element from the set without raising an error if the element is not present
print(cs_set) # Printing the set after discarding an element
cs_set.pop() # Removing a random element from the set
print(cs_set) # Printing the set after popping an element
cs_art = {'Art','Maths','Physics','CompSci'}
cs_sci = {'Biology','Maths','Physics','CompSci'}
#union of two sets
print(cs_art.union(cs_sci)) # Printing the union of two sets
#intersection of two sets   
print(cs_art.intersection(cs_sci)) # Printing the intersection of two sets
#difference of two sets
print(cs_art.difference(cs_sci)) # Printing the difference of two sets