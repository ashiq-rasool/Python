# Keyword Arguments and Default Arguments

# Keyword argument: pass a value using the parameter name.
# They do not need to follow the parameter position.
def student_info(name, course):
    print(name, "is learning", course)

student_info(course="Python", name="Ashiq")


# Default argument: use this value when no argument is passed.
def greet(name="Student"):
    print("Hello", name)

greet()           # Uses default value: Student
greet("Rahul")    # Uses the given value