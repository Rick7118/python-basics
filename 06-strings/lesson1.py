# 1. Creating strings: single quotes, double quotes, and multiline strings
first_name = 'Rick'
last_name = "Sanchez"
bio = """Line 1: Learning Python
Line 2: Practicing strings"""

print(first_name)        # Rick
print(bio)

# 2. Escape characters: \n (new line), \t (tab), \\ (backslash), \" (quote)
print("Hello\nWorld")    # prints on two lines
print("Name:\tRick")     # Name:   Rick
print("Path: C:\\python") # Path: C:\python

# 3. Concatenation (+) and repetition (*)
full_name = first_name + " " + last_name
print(full_name)         # Rick Sanchez
print("-" * 10)          # ----------

# 4. Immutability: strings CANNOT be changed in place
word = "Python"
# word[0] = "J"          # TypeError: 'str' object does not support item assignment

# Fix: build a new string using slicing and concatenation
new_word = "J" + word[1:]
print(new_word)          # Jython
print(word)              # Python (original is unchanged)
