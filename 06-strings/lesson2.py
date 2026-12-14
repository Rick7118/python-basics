# 1. Indexing: access a single character (0-based from left, negative from right)
word = "Python"
print(word[0])       # P
print(word[-1])      # n

# 2. Slicing: string[start:stop:step] (stop index is NOT included)
print(word[0:4])     # Pyth  (indices 0, 1, 2, 3)
print(word[2:5])     # tho   (indices 2, 3, 4)

# 3. Omitting start or stop
print(word[:3])      # Pyt   (from start up to index 3)
print(word[3:])      # hon   (from index 3 to the end)
print(word[:])       # Python (full copy)

# 4. Step and reversing a string
print(word[::2])     # Pto   (every 2nd character)
print(word[::-1])    # nohtyP (step -1 reverses the string)

# 5. Membership check with in / not in (case-sensitive)
sentence = "Python is fun"
print("fun" in sentence)       # True
print("Python" in sentence)    # True
print("python" in sentence)    # False (lowercase 'p' does not match)
print("Java" not in sentence)  # True
