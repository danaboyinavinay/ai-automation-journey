# print() in python is built-in function used to output data to the console. It can take multiple arguments, which will be printed in single line separated by spaces by default. You can also customize the separator and end characters using the 'sep' and 'end' parameters.
# sep=' ' and end='\n' are the default values for the 'sep' and 'end' parameters respectively. You can change these values to customize the output format.
# arguments : The values you want to print. You can pass multiple arguments separated by commas or an input to print() function.
# In python = refers to the assignment operator used to assign values to variables.
# In python == refers to the equality operator used to compare two values for equality. It returns True if the values are equal, and False otherwise.
# print() and input() are some of the built-in functions in python.
# In python, comments are used to explain the code and make it more readable. # is used to write single-line comments, while triple quotes (''' or """) are used for multi-line comments or docstrings. Comments are ignored by the interpreter and do not affect the execution of the code.

# printing hello world using print() function
print("Hello,World!") # This will output: Hello,World!


# variables are used to store data values in programming. In Python, you can create a variable by simply assigning a value to a name using the equals sign (=).
# pseudocode in python is a high-level description of an algorithm or program that uses natural language to outline the logic and flow of the code.

# Example of creating variables in Python:

# Assigning an integer value to a variable
age = 25

# Assigning a string value to a variable
name = "Alice"

# Assigning a float value to a variable
height = 5.9   

# Assigning a boolean value to a variable
is_student = True

# You can also assign multiple variables in a single line
x, y, z = 10, 20, 30    

print("Age:",age)
print("Height:",height) 
print("Is Student:",is_student)
print(x,y,z)

# input() function is used to take input from the user.It takes input as a string by default.

# Example :

# using input() function to ask user to enter their name 
name=input("What's your name? ")

# Display user name using print() function
# Both of the below print statements will output the same result, but the first one uses string concatenation while the second one uses comma to separate the values being printed.
print("Hello, "+name+"!") # Use + when you want to concatenate strings and create a single string to be printed. Spaces will not be added automatically between the values being printed.
print("Hello,",name+"!") # Use , when you want space automatically between the values being printed.

# Without end parameter
name=input("What's your name? ")
print("Hello,")
print(name)

# Using end parameter in print() function to customize the output format.
name=input("What's your name? ")
print("Hello,",end="") # end="" will prevent the print() function from adding a newline character at the end of the output, so the next print statement will continue on the same line.
print(name)

# Without sep parameter
name=input("What's your name? ")
print("Hello",name) # By default, print() function adds a space between the values

# Using sep parameter in print() function to customize the output format.
name=input("What's your name? ")
print("Hello",name,sep=",") # sep="," will add a comma between the values being printed instead of a space.
print("Hello","World",sep="-") # sep="-" will add a hyphen between the values being printed instead of a space.