# conversion of list to tuple and tuple to list
a = (1, 2, 3, 4, 5)
print(type(a))
print(a)
print(list(a))  # we have not stored it anywhere and udated it but just converted the converted tuple into list form
print(type(a))
a = list(a)
print(a)
print(type(a))
# tuples can
# be used as key for a dictionary , tuple are faster in  the list
#if the elements are mutable like list then it can be updated within the tuple
a = (1, 2, 3, 4, [10, 50], 80)
print(a)
a[4][0] = 500
print(a)
# single element tuple is created with comma after the element
a = 1,
print(type(a))
a = (1, 2, 3)
a = a * 2
print(a)
# tuple comparison
print((1, 2, 3) > (1, 0, 3))
# as tuple can be used as keys if we will convert dictnories to tuple it will give
a = tuple({1: 'abhay', 2: 'king of kings'})
print(a)
a = list({1: 'abhay', 2: 'king of kings'})
print(a)
