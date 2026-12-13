age = 21

print(age == 21)   # True   (equal to)
print(age != 21)   # False  (not equal to)
print(age > 18)    # True
print(age <= 18)   # False

age = 21
has_id = True

print(age >= 18 and has_id)   # True  (both must be True)
print(age < 18 or has_id)     # True  (at least one True)
print(not has_id)             # False (flips it)