scores = {"Rick": 88, "Alice": 95, "Bob": 79}

# 1. Looping over keys (default behavior when iterating a dict)
for name in scores:
    print(name)                    # Rick, Alice, Bob (preserves insertion order)

# 2. Looping over values
for score in scores.values():
    print(score)                   # 88, 95, 79

# 3. Looping over key-value pairs with .items() (most common!)
for name, score in scores.items():
    print(f"{name} scored {score}")

# 4. Checking if a value exists using .values()
print(95 in scores.values())       # True
