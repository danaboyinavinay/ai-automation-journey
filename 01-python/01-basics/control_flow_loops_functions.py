#  Topic -1
# Control flow statements allow you to control the flow of your program based on certain conditions. In Python, the most common control flow statements are `if`, `elif`, and `else`.

# Exercise 1: Check if the user is an adult, teenager, or child based on their age.
age=int(input("Enter your age: "))
if age>=18:
    print("You are an adult.")
elif age>=13:
    print("You are a teenager.")
else:
    print("You are a child.")


# Exercise 2: Check if a number is positive, negative, or zero.
number=int(input("Enter a number: "))
if number>0:
    print("The number is positive.")
elif number<0:
    print("The number is negative.")
else:
    print("The number is Zero")

# Exercise 3: Check the grade of a student based on their marks.
marks=int(input("Enter your marks: "))
if marks>=90:
    print("You got an A grade.")
elif marks>=75:
    print("You got a B grade.")
elif marks>=60:
    print("You got a C grade.")
elif marks>=50:
    print("You got a D grade.")
else:
    print("You got an F grade.")


# Topic -2 
# In python Loops allow you to execute the same block of code multiple times.

#  for loop - Used when you want to iterate over a sequence or repeat something a known number of times 

# Example 1: Simply print numbers from 1 to 10 using a for loop.
for i in range(1,10):
    print(i)


# Example 2: check a number is either even or odd.
for i in range(1,51):
    if i%2==0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")

# Exercise 3: Print the multiplication table of a given number using a for loop.
number=int(input("Enter a number: "))
for i in range(1,11):
     print(f"{number} x {i} = {number * i}")

# While loop - Used when you want to repeat a block of code an unknown number of times until a certain condition is met.

# Example 1: Print numbers from 1 to 10 using a while loop.
i=1
while i<=10:
    print(i)
    i+=1


# Break and continue statements - Used to control the flow of loops. The break statement is used to exit a loop prematurely, while the continue statement is used to skip the current iteration and move on to the next one.

# Example 1: Using break statement to exit a loop when a certain condition is met.

for i in range(1,10):
    if i==5:
        break
    print(i)

# Example 2: Using continue statement to skip the current iteration when a certain condition is met.

for i in range(1,10):
    if i==5:
        continue
    print(i)


# Topic -3 
# Functions are a way to organize and reuse code in Python. They allow you to define a block of code that can be called multiple times with different inputs.

# Example 1: Function without parameters
def greet():
    print("Hello, welcome to the world of Python!")
greet()  # Calling the function to execute the code inside it

# Example 2: Function with parameters
def add_numbers(num1,num2):
    print(f"The sum of {num1} and {num2} is {num1+num2}.")
add_numbers(5,10)  # Calling the function with arguments 5 and 10

# # Example 3: Function with return value
def multiply_numbers(num1,num2):
    return num1*num2
result=multiply_numbers(5,10)  # Calling the function and storing the return value
print(f"The product of 5 and 10 is {result}.")  # Printing the result returned by the function