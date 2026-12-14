import copy

# 1. TRAP: Assigning a list (=) creates an ALIAS, not a copy!
a = [1, 2, 3]
b = a                          # both a and b point to the exact same list
b.append(4)
print(a)                       # [1, 2, 3, 4]  <- a changed too!

# Fix: use .copy() or list(a) for a separate list
c = a.copy()
c.append(99)
print(a)                       # [1, 2, 3, 4]
print(c)                       # [1, 2, 3, 4, 99]

# 2. TRAP: .copy() is a SHALLOW copy (inner nested lists are still shared)
nested = [[1, 2], [3, 4]]
shallow = nested.copy()
deep = copy.deepcopy(nested)   # copies inner lists too

shallow[0].append(99)
print(nested)                  # [[1, 2, 99], [3, 4]] <- affected by shallow!
print(deep)                    # [[1, 2], [3, 4]]     <- unaffected

# 3. TRAP: sort() returns None — never write `x = nums.sort()`
nums = [3, 1, 2]
result = nums.sort()
print(result)                  # None

# 4. TRAP: Never remove items from a list while looping over it directly
# Build a new filtered list instead (see 04-loops/lesson5.py)
raw = [10, -5, 20, -1]
positive = [x for x in raw if x > 0]
print(positive)                # [10, 20]
