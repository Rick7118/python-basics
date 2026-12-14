# 1. Removing duplicates from a list
items = ["b", "a", "b", "c", "a"]

# set() removes duplicates, but does NOT keep the original order
unordered_unique = list(set(items))
print(sorted(unordered_unique))     # ['a', 'b', 'c']

# Fix when order matters: dict.fromkeys() preserves first-seen order
ordered_unique = list(dict.fromkeys(items))
print(ordered_unique)               # ['b', 'a', 'c']

# 2. TRAP: Sets can ONLY contain hashable (immutable) items
valid_set = {1, "hi", (10, 20)}     # int, str, tuple of immutables -> OK
# invalid_set = {[1, 2]}            # TypeError: unhashable type: 'list'
print(len(valid_set))               # 3

# 3. frozenset: an immutable version of a set (can be inside another set or dict key)
read_only = frozenset(["read", "write"])
print("read" in read_only)          # True
