# 1. List comprehension: concise way to build a new list from an existing one
nums = [1, 2, 3, 4, 5]
squares = [n ** 2 for n in nums]
print(squares)                 # [1, 4, 9, 16, 25]

# Filtering with an if condition inside the comprehension
evens = [n for n in nums if n % 2 == 0]
print(evens)                   # [2, 4]

# Transforming strings
names = ["  rick ", "alice", " BOB "]
clean = [name.strip().title() for name in names]
print(clean)                   # ['Rick', 'Alice', 'Bob']

# 2. Nested lists (2D grid / matrix)
grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
print(grid[0])                 # [1, 2, 3] (first row)
print(grid[1][2])              # 6         (row index 1, column index 2)

for row in grid:
    print(row)
