# 1. Updating and merging dictionaries
defaults = {"theme": "light", "font_size": 14}
user_prefs = {"theme": "dark", "show_line_numbers": True}

# Merge operator (|) creates a NEW dict (right side wins on duplicate keys, Python 3.9+)
settings = defaults | user_prefs
print(settings)     # {'theme': 'dark', 'font_size': 14, 'show_line_numbers': True}

# .update() modifies the dict IN PLACE
defaults.update(user_prefs)
print(defaults)     # {'theme': 'dark', 'font_size': 14, 'show_line_numbers': True}

# 2. Frequency counting pattern with .get(key, 0)
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
print(counts)       # {'apple': 3, 'banana': 2, 'cherry': 1}

# 3. setdefault(): sets a default only if the key is missing, then returns the value
groups = {}
groups.setdefault("A", []).append("Rick")
groups.setdefault("A", []).append("Alice")
print(groups)       # {'A': ['Rick', 'Alice']}

# 4. popitem(): removes and returns the last inserted (key, value) pair
last_item = counts.popitem()
print(last_item)    # ('cherry', 1)
