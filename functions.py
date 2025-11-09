
# writing functions
def greet(name):
    print("Hello,", name)

greet("Alice")
greet("Bob")

def add(a, b):
    return a + b

result = add(3, 5)
print("Sum:", result)

# in python all functions return None by default if no return statement is provided
def no_return():
    pass
x = no_return()
print(x) # this will print None

file = open('data.txt', 'w')  # Open a file in write mode
file.write("Hello, World!")     # Write a string to the file
file.close()                    # Close the file


# functions with default parameters
def power(base, exponent=2):
    return base ** exponent
print(power(3))        # Uses default exponent of 2, prints 9
print(power(2, 3))     # Uses exponent of 3, prints 8

# functions with variable number of arguments
def multiply(*args):
    result = 1
    for num in args:
        result *= num
    return result

multiply_result = multiply(2, 3, 4)
print("Multiplication Result:", multiply_result)  # Prints 24