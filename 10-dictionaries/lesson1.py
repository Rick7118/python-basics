# 1. Creating dictionaries: key-value pairs inside curly braces {}
student = {
    "name": "Rick",
    "age": 21,
    "course": "Python",
}
print(student["name"])             # Rick
print(len(student))                # 3

# 2. Safe lookup with .get() (avoids crashing when a key doesn't exist)
print(student.get("grade"))        # None
print(student.get("grade", "N/A")) # N/A (custom default)

# 3. Adding and updating keys
student["age"] = 22                # updates existing key
student["city"] = "Delhi"          # adds a new key
print(student)

# 4. Removing keys
removed_city = student.pop("city") # removes key and returns its value
print(removed_city)                # Delhi
del student["course"]              # deletes key without returning

# 5. Membership check: `in` checks KEYS, not values
print("name" in student)           # True
print("Rick" in student)           # False ("Rick" is a value, not a key)
