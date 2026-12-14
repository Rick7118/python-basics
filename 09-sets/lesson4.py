# 1. Subset, superset, and disjoint checks
small = {1, 2}
big = {1, 2, 3, 4}
other = {5, 6}

print(small <= big)            # True  (small.issubset(big): all of small is in big)
print(big >= small)            # True  (big.issuperset(small): big contains all of small)
print(small.isdisjoint(other)) # True  (no elements in common)

# 2. Fast membership testing (O(1) lookup — much faster than `in` on a big list)
allowed_users = {"rick", "alice", "bob"}
print("rick" in allowed_users) # True
print("eve" in allowed_users)  # False

# 3. Set comprehension: build a set using {expr for x in iterable}
words = ["Python", "python", "CODE", "code"]
normalized = {w.lower() for w in words}
print(sorted(normalized))      # ['code', 'python']
