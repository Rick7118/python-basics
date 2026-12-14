# 1. Tuple methods: tuples only have .count() and .index() (since they cannot mutate)
nums = (1, 2, 2, 3, 2)
print(nums.count(2))           # 3
print(nums.index(3))           # 3 (index of first 3)
print(2 in nums)               # True

# 2. Concatenation creates a NEW tuple
combined = (1, 2) + (3, 4)
print(combined)                # (1, 2, 3, 4)



# 4. Returning multiple values from a function actually returns a tuple
def min_max(values):
    return min(values), max(values)

low, high = min_max([12, 4, 29, 8])
print(low, high)               # 4 29
