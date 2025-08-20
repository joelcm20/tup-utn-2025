"""
Python also includes a data type for sets. A set is an unordered collection with no duplicate elements. Basic uses include membership testing and eliminating duplicate entries. Set objects also support mathematical operations like union, intersection, difference, and symmetric difference.

Curly braces or the set() function can be used to create sets. Note: to create an empty set you have to use set(), not {}; the latter creates an empty dictionary
link: https://docs.python.org/3.12/tutorial/datastructures.html#sets
"""

set1 = set("123123")
set2 = set("4564561")

print("2" in set1) # fast membership testing
print(set1) # repeated elements are removed
print(set1 | set2) # union - numbers in "set1" or "set2" or both
print(set1 & set2) # intersection - numbers in both "set1" and "set2"
print(set1 - set2) # difference - numbers in "set1" but not in "set2"

# Set type basic methods
set1.add("4") # add an element and if it already exists does nothing
set1.remove("4") # remove an element. Also raises a KeyError if the element is not in the set
set1.discard("4") # remove an element. Does not raise an error if the element is not in the set