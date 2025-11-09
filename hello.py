print("This is first line")
print('single quote')

print('x' * 20)  # prints 'x' 20 times

# Linters are used to find out errors in the python code - pylint, flake8

# python peps - python enhancement proposals


print() 

x=10

# How python code is executed?
# 1. Python interpreter reads the code
# 2. It compiles the code to bytecode
# 3. The bytecode is executed by the Python virtual machine

# variables in python
y = 20
y=2.23
y='hello'
y=False
print(x + y)  # prints 30
y= """This is a multi line
string in python"""

print(len(y))  # prints length of the string

print(y[-1])  # prints last character of the string
print(y[0])   # prints first character of the string
print(y[0:4]) # prints first 4 characters of the string character at index 0 to 3
print(y[5:])  # prints characters from index 5 to end
print(y[:4])  # prints first 4 characters of the string
print(y[::-1]) # prints the string in reverse order

course = "Python for \"Beginners"
print(course)

first_name = 'John'
last_name = 'Doe'
full_name = first_name+' '+last_name
print(full_name)
message = f'{first_name} {last_name} is a coder' # formatted string
print(message)

# below operations returns new string value and does not modify the original string

course.capitalize()  # Capitalizes the first letter of the string
course.upper()       # Converts the string to uppercase
course.lower()       # Converts the string to lowercase
course.find('y')    # Finds the index of the first occurrence of 'y' or -1 if not found
course.replace('Beginners', 'Absolute Beginners')  # Replaces 'Beginners' with 'Absolute Beginners'
course.split(' ')   # Splits the string into a list of words
course.strip()      # Removes any leading and trailing whitespace
course.startswith('Py')  # Returns True if the string starts with 'Py'
print("Py" in course)  # Returns True if 'python' is found in the string (case-sensitive)
print("Java" in course)  # Case insensitive check

# operators 
print(10 + 3)  # Addition
print(10 - 3)  # Subtraction    
print(10 * 3)  # Multiplication
print(10 / 3)  # Division (returns float)
print(10 // 3) # Floor Division (returns integer)
print(10 % 3)  # Modulus (returns remainder)
print(10 ** 3) # Exponentiation (10 to the power of 3)
print(10 > 3)  # Greater than
print(10 < 3)  # Less than
print(10 >= 3) # Greater than or equal to
print(10 <= 3) # Less than or equal to
print(10 == 3) # Equal to
print(10 != 3) # Not equal to
print(10 > 3 and 5 < 2) # Logical AND
print(10 > 3 or 5 < 2)  # Logical OR
print(not(10 > 3))      # Logical NOT
print(10 + 3 * 2)  # Operator precedence
print((10 + 3) * 2) # Using parentheses to change precedence


print(round(2.7))  # Rounds to nearest integer
print(abs(-2.7))   # Absolute value
print(pow(3, 4))   # 3 raised to the power of 4
print(min(3, 6, -1, 0))  # Minimum value
print(max(3, 6, -1, 0))  # Maximum value
print(int(2.9))    # Converts float to integer 

name = input("Enter the value : ")  # Takes input from user as string
print("Hello " + name)  # Prints Hello followed by the name entered by user
age = int(input("Enter your age: "))  # Takes input and converts to integer
print(f'You are {age} years old')  # Prints the age entered by user

print( type(x))

# Falsy values 

print(bool(0))        # False
print(bool(""))       # False
print(bool(None))     # False
print(bool([]))       # False
print(bool({}))       # False


print("bag" > "apple")  # True, lexicographical comparison
print("bag" < "apple")  # False

print(ord('a'))  # 97
print(ord('b'))  # 98

print(chr(97))   # 'a'
print(chr(98))   # 'b'

