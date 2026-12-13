# range(stop): 0 up to stop - 1 (stop is NOT included)
for i in range(5):
    print(i)      # 0, 1, 2, 3, 4

# range(start, stop, step)
for i in range(1, 6):
    print(i)      # 1, 2, 3, 4, 5

for i in range(0, 10, 2):
    print(i)      # 0, 2, 4, 6, 8

for i in range(3, 0, -1):
    print(i)      # 3, 2, 1 (counting backwards)

# enumerate(): get both index and value
names = ["Rick", "Alice", "Bob"]
for index, name in enumerate(names, start=1):
    print(f"{index}. {name}")
