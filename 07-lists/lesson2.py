# 1. Adding items to a list
items = ["pen", "book"]
items.append("eraser")         # adds one item to the end
print(items)                   # ['pen', 'book', 'eraser']

items.insert(1, "ruler")       # inserts at index 1, shifting others right
print(items)                   # ['pen', 'ruler', 'book', 'eraser']

items.extend(["bag", "glue"])  # adds each item from another list
print(items)                   # ['pen', 'ruler', 'book', 'eraser', 'bag', 'glue']

# 2. TRAP: append([a, b]) nests the whole list as ONE item; extend([a, b]) flattens it
demo = [1, 2]
demo.append([3, 4])
print(demo)                    # [1, 2, [3, 4]]

# 3. Removing items
marks = [70, 85, 90, 85, 60]
marks.remove(85)               # removes the FIRST matching value (ValueError if missing)
print(marks)                   # [70, 90, 85, 60]

last = marks.pop()             # removes & returns last item (or pass an index: pop(0))
print(last)                    # 60
print(marks)                   # [70, 90, 85]

del marks[0]                   # deletes by index without returning
print(marks)                   # [90, 85]

marks.clear()                  # empties the list
print(marks)                   # []
