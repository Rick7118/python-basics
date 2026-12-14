# 1. Searching and counting
scores = [88, 92, 75, 92, 60]
print(92 in scores)            # True  (membership check)
print(scores.count(92))        # 2
print(scores.index(75))        # 2     (index of first 75; ValueError if not found)

# 2. Built-in numeric helpers
print(min(scores))             # 60
print(max(scores))             # 92
print(sum(scores))             # 407

# 3. sorted() vs sort()
# sorted(list) returns a NEW sorted list and leaves the original unchanged
ordered = sorted(scores)
print(ordered)                 # [60, 75, 88, 92, 92]
print(scores)                  # [88, 92, 75, 92, 60]

# list.sort() changes the list IN PLACE and returns None
scores.sort(reverse=True)      # descending order
print(scores)                  # [92, 92, 88, 75, 60]

# 4. Reversing in place
letters = ["a", "b", "c"]
letters.reverse()
print(letters)                 # ['c', 'b', 'a']
