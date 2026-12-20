# directory access using key, value and items method

user = {
    "name": "Ravi",
    "age": 22,
    "role": "Admin"
}

print("User_details before any changes :- ", user, "\n")

# 1. Iterating over keys (Default behavior)
print("key of user directory :- ")

for key in user:
    print(key)
    # print("key of user directory :- ", key)   #this print (key of user directory :-) in each line

print("\n")

# 2. Iterating over values
print("values of user directory :- ")

for value in user.values():
    print(value)
    # print("value of user directory :- ", value)   #this print (value of user directory :-) in each line

print("\n")

# 3. Iterating over both (Unpacking key-value pairs)
print("key & value of user directory :- ")

for key, value in user.items():
    print(f"{key}: {value}")
    # print("key & value of user directory :- ", f"{key}: {value}")

print("\n")

# directory access using key, value and items method in list format

inventory = {"apples": 10, "bananas": 5, "oranges": 8}
print("Inventory details :- ", inventory, "\n")

print("inventory key :- ", list(inventory.keys()))       # Output: ['apples', 'bananas', 'oranges']
print("inventory values :- ", list(inventory.values()))     # Output: [10, 5, 8]

# Output: [('apples', 10), ('bananas', 5), ('oranges', 8)]
print("inventory items :- ", list(inventory.items())) 