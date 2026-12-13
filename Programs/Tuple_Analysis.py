"""
Write a Python program to create two tuples containing integer elements and perform the following operations:

Find the maximum and minimum elements in each tuple.

Concatenate the two tuples.

Find the common elements between the two tuples.

Display the concatenated tuple in ascending order.
"""

t1 = ()
t2 = ()

n = int(input("Enter number of elements in first tuple: "))
list1 = []

for i in range(n):
    x = int(input("Enter an element: "))
    list1.append(x)

t1 = tuple(list1)

m = int(input("Enter number of elements in second tuple: "))
list2 = []

for i in range(m):
    x = int(input("Enter an element: "))
    list2.append(x)

t2 = tuple(list2)

print("First tuple:", t1)
print("Second tuple:", t2)

print("Maximum element in first tuple:", max(t1))
print("Minimum element in first tuple:", min(t1))

print("Maximum element in second tuple:", max(t2))
print("Minimum element in second tuple:", min(t2))

t3 = t1 + t2
print("Concatenated tuple:", t3)

common = ()

for i in t1:
    if i in t2 and i not in common:
        common += (i,)

print("Common elements:", common)

print("Concatenated tuple in ascending order:", tuple(sorted(t3)))