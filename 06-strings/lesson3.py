# 1. Changing case
text = "hello python world"
print(text.upper())       # HELLO PYTHON WORLD
print(text.lower())       # hello python world
print(text.title())       # Hello Python World

# 2. Removing extra whitespace (great for cleaning user input)
raw = "   Rick   "
print(raw.strip())        # "Rick" (both sides)
print(raw.lstrip())       # "Rick   " (left side only)
print(raw.rstrip())       # "   Rick" (right side only)

# 3. Searching and counting
msg = "learn python, love python"
print(msg.find("python"))          # 6   (index of first match, -1 if not found)
print(msg.count("python"))         # 2
print(msg.startswith("learn"))     # True
print(msg.endswith("python"))      # True

# 4. Replacing text (returns a NEW string)
updated = msg.replace("python", "coding")
print(updated)            # learn coding, love coding
print(msg)                # learn python, love python (original unchanged)

# 5. Checking character types
print("12345".isdigit())  # True
print("Python".isalpha()) # True
print("Py3".isalpha())    # False (contains '3')
