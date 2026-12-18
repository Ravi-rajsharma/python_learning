setA = {1, 2, 3}
print ("set A :- ", setA)

setB = {3, 4, 5}
print("set B :- ",setB)

# Union (All items from both)
print("union of set A & set B :- ", setA | setB)  # Output: {1, 2, 3, 4, 5}

# Intersection (Shared items)
print("intersection of set A & set B :- ", setA & setB)  # Output: {3}

# Difference (Items in A but not in B)
print("difference of set A & set B :- ", setA - setB)  # Output: {1, 2}

# Symmetric Difference (Items unique to either set)
print("symmetric difference of set A & set B :- ", setA ^ setB)  # Output: {1, 2, 4, 5}