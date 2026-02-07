#I]smallest Number.
arr=[50,12,15,5,23,10,65]
print(arr)
min_value=arr[0]
for num in arr:
    if num > min_value:
        min_value=num
print(f"Smallest Number is: {min_value}")

#II]Largest Number.
arr=[12,15,5,23,10,65]
print(arr)
max_value=arr[0]
for num in arr:
    if num > max_value:
        max_value=num
print(f"largest Number is:{max_value}")

#III]While loop: smallest.
arr=[50,12,15,5,23,10,65]
min_value=arr[0]
i=1
while i < len(arr):
    if arr[i] < min_value:
        min_value = arr[i]
    i+=1
print("Smallest Number:",min_value)

#III]While loop: largest.
arr=[50,12,15,5,23,10,65]
max_value=arr[0]
i=1
while i < len(arr):
    if arr[i] > max_value:
        max_value = arr[i]
    i+=1
print("largest Number:",max_value)

#IV]Even and Odd in Array.
#For loop:
arr=[5,6,11,16,34,25,48,41,50]
print(arr)
for i in arr:
    if i%2==0:
        print(f"{i} is an even Number.")
for i in arr:
    if i%2==1:
        print(f"{i} is an odd Number.")
#While loop:
i=0
while i<len(arr):
    if arr[i]%2==0:
        print(f"{i} is an even Number.")
    i+=1
while i<len(arr):
    if arr[i]%2==1:
        print(f"{i} is an odd number.")
    i+=1

'''To find list of even and odd numbers from mixture of even and odd numbers
   in am array using for and while loops.'''
arr=[5,6,11,16,34,25,48,41,50]
odd_value=[]
even_value=[]
for i in arr:
    if i%2==0:
        even_value.append(i)
    else:
        odd_value.append(i)
print("Even numbers in an array:",even_value)
print("Odd numbers in an array:",odd_value)
