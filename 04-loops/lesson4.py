# break: exit the loop immediately
nums = [4, 7, 12, 9, 15]
for n in nums:
    if n > 10:
        print(f"First number > 10 is {n}")   # 12
        break

# continue: skip the rest of this iteration and move to the next one
for i in range(1, 6):
    if i == 3:
        continue
    print(i)      # 1, 2, 4, 5

# for...else: else runs ONLY if the loop finished without hitting break
target = 99
for n in nums:
    if n == target:
        print("Found")
        break
else:
    print("Not found")   # runs because break never happened
