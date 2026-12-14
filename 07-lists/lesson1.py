# 1. Creating lists: ordered, mutable collections inside square brackets []
fruits = ["apple", "banana", "cherry"]
empty = []
mixed = ["Rick", 21, True]     # lists can hold mixed types (usually keep items similar)

print(fruits)                  # ['apple', 'banana', 'cherry']
print(len(fruits))             # 3

# 2. Indexing and slicing (just like strings)
print(fruits[0])               # apple
print(fruits[-1])              # cherry
print(fruits[0:2])             # ['apple', 'banana']

# 3. Mutability: unlike strings, lists CAN be modified in place
fruits[1] = "mango"
print(fruits)                  # ['apple', 'mango', 'cherry']

# Updating a slice replaces multiple items at once
nums = [10, 20, 30, 40]
nums[1:3] = [200, 300]
print(nums)                    # [10, 200, 300, 40]
