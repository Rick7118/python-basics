# Set operations compare two sets (each supports both an operator and a method)
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# 1. Union (|): all items in either set
print(a | b)                   # {1, 2, 3, 4, 5, 6}
print(a.union(b))              # {1, 2, 3, 4, 5, 6}

# 2. Intersection (&): only items present in BOTH sets
print(a & b)                   # {3, 4}
print(a.intersection(b))       # {3, 4}

# 3. Difference (-): items in `a` that are NOT in `b`
print(a - b)                   # {1, 2}
print(b - a)                   # {5, 6} (order matters!)

# 4. Symmetric difference (^): items in `a` or `b`, but NOT both
print(a ^ b)                   # {1, 2, 5, 6}
print(a.symmetric_difference(b))  # {1, 2, 5, 6}
