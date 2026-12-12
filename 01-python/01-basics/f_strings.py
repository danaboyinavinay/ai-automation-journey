# f-strings are a way to format strings in Python. They allow you to embed expressions inside string literals, using curly braces {}.

# Example of using f-strings in Python:
name="vinay"
age=22
height=5.7
length=123.6784
a=89
b=1
# Using f-strings to format and display information
print(f"My name is {name}, I am {age} years old, and my height is {height} feet.")
print(f"The length of the object is {length:.2f} units.")  # Formatting to 2 decimal places
print(f"Next year, I will be {age + 1} years old.")  # Embedding an expression
print(f"The sum of {a} and {b} is {a + b}.")  # Embedding an expression for addition
print(f"{a+b}")