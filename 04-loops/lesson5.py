# 1. Accumulator pattern (sum/count) — always initialize BEFORE the loop
prices = [120, 450, 80]
total = 0
for price in prices:
    total += price
print(f"Total: {total}")   # 650

# 2. Filtering into a new list (don't modify a list while looping over it)
marks = [42, 88, 35, 91, 60]
passed = []
for m in marks:
    if m >= 50:
        passed.append(m)
print(passed)              # [88, 91, 60]

# Shortcut (list comprehension): same as above in one line
passed_fast = [m for m in marks if m >= 50]
print(passed_fast)         # [88, 91, 60]

# 3. Nested loops (inner loop finishes fully for each outer step)
for row in range(1, 4):
    for col in range(1, 4):
        print(f"{row * col:2}", end=" ")
    print()
