#ASSIGNMENT No.1 :- ARRAY OPERATIONS.
'''Implement a python program to perform the following operations on a one-dimensional array:
     a.Insert an element at a specific position.
     b.Delete an element from a specific position.
     c.Search for an element in the array.
     d.Display the array contents.'''

#Array of Strings.
print("@-Array Creation")
array=['Siddhi','Priyanka','Gaurav','Sharvari','Sakshi']
print(array)
print("@-Appending Array.")
array.append('new')
print(array)

#a]Insert an element at a specific position.
print("@-Inserting into Array")
array.insert(2,'New1')
print(array)
print("@-Removing from an Array.")
array.remove('New1')
print(array)
print("@-Poppinig an Array.")
array.pop()
print(array)

#b]Delete an element from a specific position.
pos=int(input("Enter thr position of an element:"))
del(array[pos])
print(array)

#c]Search for an element in the array.
name=input("Enter the name to search:")
if name in array:
    print(f"{name} found")
else:
    print(f"{name} not found")

#d]Display the array contents.
print(array)

#Array of Numbers.
print("@-Array Creation")
array1=[10,20,30,40,50]
print(array1)
print("@-Appending Array.")
array1.append('60')
print(array1)

#a]Insert an element at a specific position.
print("@-Inserting into Array")
array1.insert(2,'25')
print(array1)
print("@-Removing from an Array.")
array1.remove('25')
print(array1)
print("@-Poppinig an Array.")
array1.pop()
print(array1)

#b]Delete an element from a specific position.
pos=int(input("Enter thr position of an element:"))
del(array1[pos])
print(array1)

#c]Search for an element in the array.
number=input("Enter the number to search:")
if number in array1:
    print(f"{number} found")
else:
    print(f"{number} not found")

#d]Display the array contents.
print(array1)
