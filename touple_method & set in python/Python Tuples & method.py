# Creation and operation
# Unpacking :- name, age, status = mixed_tuple

empty_tuple = ()
print ("empty_tuple :- ", empty_tuple)

single_item_tuple = (5,)  # Note the trailing comma; vital for single items
print ("single_item_tuple :- ", single_item_tuple)

mixed_tuple = ("Alice", 25, True)
print ("mixed touple :- ",mixed_tuple)

# Accessing items (Zero-indexed)
print("accessing 1st index(0) of mixed touple :- ",mixed_tuple[0])  # Output: Alice

# Slicing
numbers = (10, 20, 30, 40, 50)
print("touple slicing :- ",numbers[1:4], "\n")  # Output: (20, 30, 40)

# Tuple Methods
t = (1, 2, 3, 2, 4)
print("touple for method :- ", t)

print("count 2 in touple :- ", t.count(2))  # Output: 2
print(t[3])  # Output: 2