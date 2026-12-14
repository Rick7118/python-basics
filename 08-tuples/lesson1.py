# 1. Creating tuples: ordered, IMMUTABLE collections inside parentheses ()
point = (10, 20)
colors = ("red", "green", "blue")
empty = ()

print(point)                   # (10, 20)
print(len(colors))             # 3

# 2. TRAP: A 1-item tuple MUST have a trailing comma, otherwise it is just parentheses
not_a_tuple = (42)
one_item = (42,)
print(type(not_a_tuple))       # <class 'int'>
print(type(one_item))          # <class 'tuple'>

# 3. Indexing and slicing (works just like lists and strings)
print(colors[0])               # red
print(colors[-1])              # blue
print(colors[0:2])             # ('red', 'green')

# 4. Immutability: you cannot add, remove, or reassign elements in a tuple
# point[0] = 99                # TypeError: 'tuple' object does not support item assignment
