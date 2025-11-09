
temp = 35

if temp > 30:
    print("It's a hot day")
    print("Drink plenty of water")
elif temp > 20:
    print("It's a nice day")
    print("Enjoy your day!")
else:
    print("It's a cold day")
    print("Wear warm clothes")


# ternary operator

age = 25
message = "Eligible" if age >= 18 else "Not eligible"
print(message)


# logical operators
is_adult = age >= 18
has_permission = True

if is_adult and has_permission:
    print("Access granted")
else:
    print("Access denied")

if is_adult or has_permission:
    print("Partial access granted")
else:   
    print("No access granted")

if not has_permission:
    print("Permission not granted")
else:
    print("Permission granted")

# chaining comparison operators     
if 18 <= age < 65:
    print("You are an adult.")
else:
    print("You are not an adult.")


for char in "Hello":
    print(char)

for number in [1, 2, 3, 4, 5]:
    print(number)

for number in range(0, 3):
    print(number)

for number in range(3):
    print("Attempt", number , number * ".")

for number in range(1, 6, 2): # step of 2 - increments by 2
    print(number)

# for with else
for number in range(3):
    print("Attempt", number)
else:
    print("All attempts completed")

# break and continue statements
for number in range(5):
    if number == 3:
        print("Breaking the loop")
        break
    print(number)

for number in range(5):
    if number == 3:
        print("Skipping number 3")
        continue
    print(number)

# range returns iterable objects we can iterate is using for loop or convert it to list
print(list(range(5)))


# while loop
count = 0
while count < 5:
    print("Count:", count)
    count += 1
else:
    print("Counting completed")

# infinite loop example (commented out to prevent execution)
# while True:   
#     print("This is an infinite loop")
