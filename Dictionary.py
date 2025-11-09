# dictionary is mutable, unordered collection of key and value pairs.

student = {
    "name": "Alice",
    "age": 21,
    "course": "Computer Science"
}


# here keys must be unique and immutable (string, number, or tuple)
# values can be of any data type and can be duplicated.

# creating dictionary using dict() constructor
employee = dict(name="Bob", age=30, department="HR")
person = {"name": "John", "age": 30}

# creating from a list of tuples
pairs = [("a", 1), ("b", 2)]
d = dict(pairs)
print(d)  # {'a': 1, 'b': 2}

empty = {}

student = {"name": "Alice", "age": 21, "course": "CS"}

# Access value
print(student["name"])  # Alice

# Modify value
student["age"] = 22

# Add new key-value pair
student["grade"] = "A"

# Remove key-value pair
del student["course"]

print(student)


# safe access using get() method
student = {"name": "Alice"}
print(student.get("age"))          # None
print(student.get("age", "N/A"))   # 'N/A'

# pop() method
age = student.pop("age", "N/A")  # returns 'N/A' 
# since 'age' key doesn't exist

student.popitem()  # removes and returns
# last inserted (key, value) pairs

copied_student = student.copy()  # returns a shallow copy of the dictionary

cleared_student = student.clear()  # removes all items from the dictionary


# keys
for key in student:
    print(key, student[key])

# values
for value in student.values():
    print(value)

# items
for key, value in student.items():
    print(key, value)



# Dictionary comprehension
squares = {x: x*x for x in range(5)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

even_squares = {x: x**2 for x in range(6) if x % 2 == 0}
print(even_squares)  # {0: 0, 2: 4, 4: 16}

# Nested dictionaries
students = {
    "Alice": {"age": 22, "major": "CS"},
    "Bob": {"age": 20, "major": "Math"}
}

print(students["Alice"]["major"])  # CS


# dictionary lookup speed is constant time O(1) on average
# unlike list where lookup time is O(n)
# due to hashing mechanism used in dictionaries.
# Dictionaries are widely used for various applications
# like caching, indexing, and implementing associative arrays.

# count frequency of words in a sentence
text = "apple banana apple orange banana apple"
words = text.split()
freq = {}

for word in words:
    freq[word] = freq.get(word, 0) + 1

print(freq)  # {'apple': 3, 'banana': 2, 'orange': 1}


# dictionary functions keys, values, items are
# are live views into the dictionary's contents.
# they reflect the live changes made to the dictionary.

# merging 
a = {"x": 1, "y": 2}
b = {"y": 3, "z": 4}
merged = a | b
print(merged)  # {'x': 1, 'y': 3, 'z': 4}


# update
a |= b
print(a)  # {'x': 1, 'y': 3, 'z': 4}


