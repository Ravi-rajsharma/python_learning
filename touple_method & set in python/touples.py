# touples is a built in data type that let us creat immutable sequence if value in python

tup = (87, 64, 33, 95, 76)
print ("tup(0) = ",tup[0])

#tup[0] = 43     # changes not allowed in python touple
#if any line missing in touple method then it will give error

tup1 = ()
print ("tup1 = ",tup1)

tup2 = (1,)
print ("tup2 = ",tup2)

tup3 = (1, 2, 3)
print ("tup3 = ",tup3)

# touple method (error in touple method index)
method = (1, 2, 1, 4, 5, 1)

print("method.index(1) = ", method.index(1)) #it define only 1st index of element in touple
print("method.count(1) = ", method.count(1))