# 1. Adding items
tags = {"python", "basics"}
tags.add("sets")               # adds a single item
tags.add("python")             # already present -> ignored (no duplicates)
tags.update(["loops", "lists"]) # adds multiple items from any iterable
print(sorted(tags))            # ['basics', 'lists', 'loops', 'python', 'sets']

# 2. Removing items: remove() vs discard()
tags.remove("basics")          # removes item; raises KeyError if missing!
tags.discard("not_there")      # safe: does NOTHING if item is missing

# 3. pop() and clear()
removed = tags.pop()           # removes and returns an arbitrary item (error if empty)
print(f"Popped: {removed}")

tags.clear()                   # empties the set -> set()
print(tags)                    # set()
