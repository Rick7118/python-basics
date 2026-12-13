age = 22
has_id = True
is_banned = False

# and: both must be True | or: at least one True | not: flips True/False
if age >= 18 and has_id and not is_banned:
    print("Allowed in")

# Use parentheses when mixing and/or (not > and > or)
is_member = False
total = 1200
if (is_member or total >= 1000) and not is_banned:
    print("Discount applied")

# Chained comparisons work naturally in Python
if 18 <= age <= 65:
    print("Working age")
