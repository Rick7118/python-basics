# 1. Nested dictionaries (storing structured records)
users = {
    "u1": {"name": "Rick", "role": "admin", "skills": ["Python", "SQL"]},
    "u2": {"name": "Alice", "role": "editor", "skills": ["Python"]},
}

print(users["u1"]["name"])         # Rick
print(users["u1"]["skills"][0])    # Python

# Safe nested lookup with chained .get()
print(users.get("u3", {}).get("name", "Unknown"))  # Unknown

# 2. Dictionary comprehension: {key_expr: value_expr for item in iterable}
nums = [1, 2, 3, 4]
squares = {n: n ** 2 for n in nums}
print(squares)                     # {1: 1, 2: 4, 3: 9, 4: 16}

# Filtering inside a dict comprehension
scores = {"Rick": 88, "Alice": 95, "Bob": 42}
passed = {name: score for name, score in scores.items() if score >= 50}
print(passed)                      # {'Rick': 88, 'Alice': 95}
