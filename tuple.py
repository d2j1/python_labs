
# Tuple is ordered, immutable, and allows duplicate elements.
# Tuples can store any data type including other tuples.
# Create a tuple
fruits = ("apple", "banana", "cherry")
print(fruits)

person = ("Alice", 25, "Engineer")


# single element tuple - we need a comma at the end or else
#  it will not be recognized as a tuple
single_element_tuple = ("apple",)
print(single_element_tuple)

# tuple packing 
packed_tuple = "banana", 30, False
print(packed_tuple)


# tuple unpacking
coordinates = (10, 20)
x, y = coordinates
print(f"x: {x}, y: {y}")


# accessing elements
print(fruits[1])  # banana

# copying tuples
original_tuple = (1, 2, 3)
copied_tuple = original_tuple
print(copied_tuple)  # (1, 2, 3)

# Tuples are immutable, so we cannot add or remove elements
# However, we can concatenate tuples to create a new one
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
concatenated = tuple1 + tuple2
print(concatenated)  # (1, 2, 3, 4, 5, 6)

t = ()
t = t + (4, 5)
print(t)  # (4, 5)


# repeating tuples
repeated = ("hi",) * 3
print(repeated)  # ("hi", "hi", "hi")

# membership testing
print("banana" in fruits)  # True


# iterating through a tuple
for fruit in fruits:
    print(fruit)
    


# tuple methods
numbers = (1, 2, 3, 2, 4, 2)
count_twos = numbers.count(2)
print(count_twos)  # 3

index_of_three = numbers.index(3)
print(index_of_three)  # 2

# length of tuple
print(len(fruits))  # 3

# enumerate
for index, fruit in enumerate(fruits):
    print(index, fruit)
    print(fruit)

# tuple unpacking

person = ("Alice", 25, "Engineer")
name, age, job = person
print(name, age, job)


# flexible unpacking
nums = (1, 2, 3, 4, 5)
a, *b, c = nums
print(a)  # 1
print(b)  # [2, 3, 4]
print(c)  # 5


# nested tuples 
nested = (1, 2, (3, 4), 5)
print(nested[2])  # (3, 4)

# using tuples as dictionary keys
my_dict = {
    (1, 2): "point A",
    (3, 4): "point B"
}
print(my_dict[(1, 2)])  # point A

# List is slower than tuples because they are mutable 
# and require more overhead to manage changes.
# Tuples are faster due to their immutability and fixed size.
# we can not use list as dictionary keys because they are mutable
# but we can use tuples as they are immutable

# Tuple can contain mutable objects like lists  
# and we can modify those mutable objects inside the tuple.
mutable_tuple = (1, 2, [3, 4])
mutable_tuple[2][0] = 99
print(mutable_tuple)  # (1, 2, [99, 4])
# However, we cannot change the structure of the tuple itself
# mutable_tuple[0] = 10  # This will raise an error

# tuples are hashable if all their elements are hashable.
# like we can use the tuple (1, 2, 3) as a dictionary key

