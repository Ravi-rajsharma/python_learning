# How .popitem() different from .pop()

inventory = {"apples": 10, "bananas": 5, "oranges": 8}
print ("inventory :- ", inventory, "\n")

# .pop() targets the key you choose and returns just its value
bananas_count = inventory.pop("bananas")

print("total number of removed bananas :- ", bananas_count)  # Output: 5
print("inventory after removing bananas :- ", inventory, "\n")      # Output: {'apples': 10, 'oranges': 8}

# .popitem() removes the last inserted entry and returns both key and value
last_entry = inventory.popitem()

print("last entry removed :- ", last_entry)     # Output: ('oranges', 8)
print("inventory after removing last entry :- ", inventory)      # Output: {'apples': 10}