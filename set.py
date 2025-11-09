
# set is unordered, mutable and unindexed 
# collection of unique elements 

# creating set  
my_set = {1, 2, 3, 4}
print(my_set)  # {1, 2, 3, 4}

nums = set([1, 2, 2, 3])
print(nums)  # {1, 2, 3}  (duplicates removed)

empty_set = set()  

# set cannot contain mutable elements like lists 
# or dictionaries

s = {1, 2, 3, 3, 2, 1}
print(s)  # {1, 2, 3}


# adding single element
s.add(4)
print(s)  # {1, 2, 3, 4}

# adding multiple elements
s.update([6,7])

s.remove(2) # raises error when if not found

s.discard(5) # does not raise error if not found

s.pop() # removes and returns an random element

# membership testing
print(3 in s)  # True
print(5 not in s)  # True

s.clear() # removes all elements

# union combines two sets and returns a new set of 
# unique elements from both sets

s2={1,2,3}
s_union = s.union(s2)
print(s_union)  # {1, 2, 3, 4, 6, 7}

# Intersection returns a new set with elements
# common to both sets
s3={3,4,5}
s_intersection = s.intersection(s3)
print(s_intersection)  # {4}

# difference returns a new set with elements
# in the first set but not in the second
s_difference = s.difference(s3)
print(s_difference)  # {1, 2, 6, 7}

# issubset and superset
subset = {1,2}
print(subset.issubset(s))  # True
print(s.issuperset(subset))  # True


# remove duplicates from a list using set
my_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = list(set(my_list))

# sets are implemented using hash tables, so operations like
# add, remove, and membership testing are 
# on average O(1) time complexity.

