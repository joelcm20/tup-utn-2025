"""
Another useful data type built into Python is the dictionary. Dictionaries are sometimes found in other languages as “associative memories” or “associative arrays”. Unlike sequences, which are indexed by a range of numbers, dictionaries are indexed by keys, which can be any immutable type; strings and numbers can always be keys. Tuples can be used as keys if they contain only strings, numbers, or tuples; if a tuple contains any mutable object either directly or indirectly, it cannot be used as a key. You can’t use lists as keys, since lists can be modified in place using index assignments, slice assignments, or methods like append() and extend().

It is best to think of a dictionary as a set of key: value pairs, with the requirement that the keys are unique (within one dictionary). A pair of braces creates an empty dictionary: {}. Placing a comma-separated list of key:value pairs within the braces adds initial key:value pairs to the dictionary; this is also the way dictionaries are written on output.

The main operations on a dictionary are storing a value with some key and extracting the value given the key. It is also possible to delete a key:value pair with del. If you store using a key that is already in use, the old value associated with that key is forgotten. It is an error to extract a value using a non-existent key.

Performing list(d) on a dictionary returns a list of all the keys used in the dictionary, in insertion order (if you want it sorted, just use sorted(d) instead). To check whether a single key is in the dictionary, use the in keyword.

link: https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries
"""

# using dictionary
dictionary = {"a": 1, "b": 2, "c": 3} # creating a dictionary
dictionary["d"] = 4 # adding a new key:value pair. If the key already exists, its value is updated
print(dictionary["a"]) # getting the value of a key. Raises a KeyError if the key is not in the dictionary
print(dictionary.get("a")) # getting the value of a key. Returns None if the key is not in the dictionary
del dictionary["a"] # deleting a key:value pair
print(list(dictionary)) # getting the list of keys
print("b" in dictionary) # checking if a key is in the dictionary
print(dictionary)

# The dict() constructor builds dictionaries directly from sequences of key-value pairs:
dictionary2 = dict([("a", 1), ("b", 2), ("c", 3)])
print(dictionary2)

# Looping through a dictionary
for key in dictionary: # iterating over keys
    print(key)

for key in dictionary.keys(): # iterating over keys
    print(key)

for value in dictionary.values(): # iterating over values
    print(value)

for key, value in dictionary.items(): # iterating over keys and values
    print(key, value)
    
for key in dictionary:
    print(key, dictionary[key]) # iterating over keys and values