# 1. split(): break a string into a list of strings
csv_line = "Rick,21,Python"
parts = csv_line.split(",")
print(parts)                  # ['Rick', '21', 'Python']

sentence = "one   two   three"
print(sentence.split())       # ['one', 'two', 'three'] (split() handles any whitespace)

# 2. join(): combine a list of strings into one string using a separator
words = ["Python", "is", "awesome"]
joined = " ".join(words)
print(joined)                 # Python is awesome
print("-".join(words))        # Python-is-awesome

# 3. f-string formatting: decimals, alignment, and debugging
price = 49.5
print(f"Price: {price:.2f}")  # Price: 49.50 (2 decimal places)

name = "Rick"
print(f"|{name:<8}|")         # |Rick    | (left-aligned, width 8)
print(f"|{name:>8}|")         # |    Rick| (right-aligned, width 8)
print(f"|{name:^8}|")         # |  Rick  | (centered, width 8)

score = 95
print(f"{score=}")            # score=95 (handy for quick debugging)
