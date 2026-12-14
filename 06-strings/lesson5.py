# 1. TRAP: String methods do NOT modify the string in place
name = "  rick  "
name.strip()                  # result is thrown away!
print(repr(name))             # '  rick  '

# Fix: assign the returned string back (you can also chain methods)
clean_name = name.strip().title()
print(clean_name)             # Rick

# 2. TRAP: index() crashes if not found; find() returns -1 safely
text = "hello"
print(text.find("z"))         # -1 (safe to check with if pos != -1:)
# print(text.index("z"))      # ValueError: substring not found

# 3. Case-insensitive comparison: normalize both sides first
saved_user = "Rick"
entered_user = "rIcK"
print(saved_user.casefold() == entered_user.casefold())  # True

# 4. Building a string from many pieces: prefer join() over += in a loop
chars = ["P", "y", "t", "h", "o", "n"]
result = "".join(chars)
print(result)                 # Python
