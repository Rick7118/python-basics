# 1. When to use a tuple vs a list
# - Tuple: fixed structure / record (coordinates, RGB color, DB row)
# - List: collection of similar items that grows or shrinks (cart, tasks)
rgb = (255, 128, 0)
tasks = ["read", "code"]

# 2. TRAP: A tuple cannot swap out its slots, BUT a mutable object inside it can change!
data = ("Rick", [80, 90])
# data[1] = [100]              # TypeError: cannot replace the list reference
data[1].append(95)             # allowed: we mutated the list inside the tuple
print(data)                    # ('Rick', [80, 90, 95])

# 3. Hashability: tuples of immutable values can be dict keys or set items (lists cannot)
locations = {
    (28.6, 77.2): "Delhi",
    (19.0, 72.8): "Mumbai",
}
print(locations[(28.6, 77.2)]) # Delhi
