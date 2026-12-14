def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

print(greet("Rick"))             # Hello, Rick
print(greet("Rick", "Hi"))       # Hi, Rick
print(greet("Rick", greeting="Yo"))  # Yo, Rick