# Avoid deep nesting by flattening with elif
age = 20
has_ticket = True

if age < 18:
    print("Must be 18+")
elif not has_ticket:
    print("Buy a ticket first")
else:
    print("Welcome!")

# One-line conditional (ternary) for simple value choices
status = "adult" if age >= 18 else "minor"
print(status)   # adult

# Common trap: NEVER write `if day == "Sat" or "Sun":` ("Sun" is always truthy!)
day = "Mon"
if day == "Sat" or day == "Sun":     # or: if day in ("Sat", "Sun"):
    print("Weekend")
else:
    print("Weekday")
