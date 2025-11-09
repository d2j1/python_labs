
# python lists 

# A list is a collection which is ordered and changeable.
#  Allows duplicate members.
# mutable and can store any data type including other lists.

# Create a list
fruits = ["apple", "banana", "cherry"]
print(fruits)

fruits2 = list(("apple", "banana", "cherry")) # note the double round-brackets
print(fruits2)

# Access items
print(fruits[1])  # banana
print(fruits[-1]) # cherry
print(fruits[1:3]) # ['banana', 'cherry']
print(fruits[:2])  # ['apple', 'banana']
print(fruits[::2]) # ['apple', 'cherry']
print(fruits[-3:-1]) # ['apple', 'banana']

# Change item values
fruits[1] = "blackcurrant"
print(fruits)  # ['apple', 'blackcurrant', 'cherry']
fruits[-1] = "orange"
print(fruits)  # ['apple', 'blackcurrant', 'orange']


mixed_list = [1, "hello", 3.14, True, [1, 2, 3]]

# add one item to the list
fruits.append("kiwi")

# add multiple items to the list
fruits.extend(["mango", "grape"])

# insert an item at a specific position
fruits.insert(1, "blueberry")

# removing items    
fruits.remove("banana")  # removes first occurrence of "banana"
popped_item = fruits.pop()  # removes and returns the last item
del fruits[0]  # deletes the first item
fruits.clear()  # removes all items
fruits.pop(2)  # removes and returns the item at index 2
fruits.index("cherry")  # returns the index of the first occurrence of "cherry"
fruits.count("apple")  # returns the number of occurrences of "apple"
fruits.sort()  # sorts the list in ascending order
fruits.reverse()  # reverses the order of the list
fruits.copy()  # returns a shallow copy of the list
fruits.sort(reverse=True)  # sorts the list in descending order


# Loop through a list
for fruit in fruits2:
    print(fruit)

# index and value iteration
for index, fruit in enumerate(fruits2):
    print(index, fruit)


# List comprehension
squared_numbers = [x**2 for x in range(10)]
print(squared_numbers)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]


numbers = [10, 15, 20, 25, 30]
filtered = []
for n in numbers:
    if n > 20:
        filtered.append(n)

print(filtered)  # [25, 30]


# Using list comprehension
filtered_comp = [n for n in numbers if n > 20]
print(filtered_comp)  # [25, 30]

numbers = [10, 15, 20, 25, 30]

def is_even(n):
    return n % 2 == 0

# Using filter() function
filtered = filter(is_even, numbers)
print(list(filtered))  # [10, 20, 30]

# short lambda function with filter
filtered = filter(lambda n: n > 20, numbers)
print(list(filtered))  # [25, 30]


# filtering out empty and None values
data = ["apple", "", None, "banana", " ", "cherry"]
cleaned = [item for item in data if item and item.strip()]
print(cleaned)  # ['apple', 'banana', 'cherry']

# Nested lists
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0][1])  # 2

for row in matrix:
    for item in row:
        print(item, end=' ')
    print()

# Flattening a nested list
flat_list = [item for sublist in matrix for item in sublist]

print(flat_list)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]


# copying lists

a = [1, 2, 3]
b = a
b[0] = 99
print(a)  # [99, 2, 3]  (both refer to same list)

# shallow copy

c = a.copy()
c[1] = 88
print(a)  # [99, 2, 3]

# deep copy
import copy
d = [[1, 2], [3, 4]]
e = copy.deepcopy(d)
e[0][0] = 99
print(d)  # [[1, 2], [3, 4]] (original remains unchanged)
print(e)  # [[99, 2], [3, 4]] (deep copy is modified)

# what is shallow copy
nested = [[1, 2], [3, 4]]
shallow_copy = nested.copy()    
shallow_copy[0][0] = 99
print(nested)        # [[99, 2], [3, 4]] (original is affected because inner lists are shared)
print(shallow_copy)  # [[99, 2], [3, 4]] (shallow copy is modified)

# what is deep copy
nested = [[1, 2], [3, 4]]
deep_copy = copy.deepcopy(nested)
deep_copy[0][0] = 99
print(nested)    # [[1, 2], [3, 4]] (original remains unchanged)
print(deep_copy) # [[99, 2], [3, 4]] (deep copy is modified)


# concatination
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2
print(combined)  # [1, 2, 3, 4,
                    #  5, 6]
# repetition
repeated = list1 * 3
print(repeated)  # [1, 2, 3, 1, 2, 3, 1, 2, 3]

# membership
print(2 in list1)    # True
print(10 not in list1) # True

# length
print(len(list1))  # 3
# min and max
print(min(list1))  # 1
print(max(list1))  # 3

# sum
print(sum(list1))  # 6

# converting other data types to list
string = "hello"
char_list = list(string)
print(char_list)  # ['h', 'e', 'l', 'l', 'o']
tuple_data = (1, 2, 3)
tuple_list = list(tuple_data)
print(tuple_list)  # [1, 2, 3]
set_data = {1, 2, 3}
set_list = list(set_data)
print(set_list)  # [1, 2, 3] (order may vary)

# sort by len
words = ["apple", "fig", "banana", "kiwi", "cherry"]
words.sort(key=len)

print(words)  # ['fig', 'kiwi', 'apple', 'banana', 'cherry']

# sort by last character
words.sort(key=lambda x: x[-1])

print(words)  # ['banana', 'apple', 'fig', 'kiwi', 'cherry']

# nums to list
nums = [1, 2, 3]
joined = ', '.join(map(str, nums))  # "1, 2, 3"

# using map and filter
nums = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, nums))
filtered = list(filter(lambda x: x % 2 == 0, nums))

