# Default parameters: used when the caller doesn't pass a value.
# Parameters with defaults go AFTER those without.
def power(base, exponent=2):
    return base ** exponent

print(power(5))                      # 25
print(power(2, 3))                   # 8
print(power(exponent=3, base=2))     # 8


def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

print(greet("Rick"))                 # Hello, Rick
print(greet("Rick", "Hi"))           # Hi, Rick
print(greet("Rick", greeting="Yo"))  # Yo, Rick


# TRAP: never use a list or dict as a default (shared by all calls).
def add_item_bad(item, bucket=[]):
    bucket.append(item)
    return bucket

print(add_item_bad(1))    # [1]
print(add_item_bad(2))    # [1, 2]  <- surprise, same list reused


# Fix: default to None and create the list inside.
def add_item(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(add_item(1))    # [1]
print(add_item(2))    # [2]