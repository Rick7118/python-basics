# 1. Creating sets: unordered collections of UNIQUE items inside curly braces {}
numbers = {1, 2, 3, 2, 1}       # duplicates are automatically removed
print(numbers)                 # {1, 2, 3}
print(len(numbers))            # 3

# 2. TRAP: {} creates an empty DICTIONARY, NOT an empty set!
not_a_set = {}
empty_set = set()              # always use set() for an empty set
print(type(not_a_set))         # <class 'dict'>
print(type(empty_set))         # <class 'set'>

# 3. Creating a set from a list or string
unique_letters = set("banana")
print(sorted(unique_letters))  # ['a', 'b', 'n']

# 4. Unordered: sets do NOT support indexing or slicing
# print(numbers[0])            # TypeError: 'set' object is not subscriptable
