# directory Creation

user = {
    "name": "Ravi",
    "age": 22,
    "role": "Admin"
}

print("User_details before any changes :- ", user, "\n")

# 1. Iterating over keys (Default behavior)
for key in user:
    print("key of user directory :- ", key)

print("\n")

# 2. Iterating over values
for value in user.values():
    print("value of user directory :- ", value)

print("\n")

# 3. Iterating over both (Unpacking key-value pairs)
for key, value in user.items():
    print("key & value of user directory :- ", f"{key}: {value}")
print("\n")
