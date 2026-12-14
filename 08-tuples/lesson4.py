# 1. Looping over a list of tuples (common for fixed records)
students = [
    ("Rick", 88),
    ("Alice", 95),
    ("Bob", 79),
]

# Unpack each tuple right inside the for-loop header
for name, score in students:
    print(f"{name}: {score}")

# 2. enumerate() produces (index, item) tuples
langs = ("Python", "Go", "Rust")
for idx, lang in enumerate(langs, start=1):
    print(f"{idx}. {lang}")

# 3. zip() pairs items from multiple sequences into tuples
names = ["Rick", "Alice", "Bob"]
grades = ["B", "A", "C"]

for name, grade in zip(names, grades):
    print(f"{name} got {grade}")
