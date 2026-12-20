# directory Creation

user = {
    "name": "Ravi",
    "age": 22,
    "role": "Admin"
}

print("User_details before any changes :- ", user, "\n")

# Add or update
user["email"] = "Ravi@example.com"  # Adds new pair
print("user_email :- ", user["email"])

print("user_details after email add :- ", user)

user["age"] = 31  # Updates existing key_value
print ("User_details after age update :- ", user, "\n")