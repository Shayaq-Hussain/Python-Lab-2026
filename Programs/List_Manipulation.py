"""
Write a Python program to accept n numbers into a list and perform the following operations using user-defined functions:

Find the sum of all even numbers.

Find the sum of all odd numbers.

Count the number of positive and negative numbers.

Display the second-largest element in the list.
"""

def even_sum(a):
    s = 0
    for i in a:
        if i % 2 == 0:
            s += i
    return s

def odd_sum(a):
    s = 0
    for i in a:
        if i % 2 != 0:
            s += i
    return s

def count_numbers(a):
    p = n = 0
    for i in a:
        if i > 0:
            p += 1
        elif i < 0:
            n += 1
    return p, n

def second_largest(a):
    b = sorted(set(a), reverse=True)
    if len(b) >= 2:
        return b[1]
    return None

n = int(input("Enter number of elements: "))
list1 = []

for i in range(n):
    x = int(input("Enter a number: "))
    list1.append(x)

print("List:", list1)
print("Sum of even numbers:", even_sum(list1))
print("Sum of odd numbers:", odd_sum(list1))

p, q = count_numbers(list1)
print("Positive numbers:", p)
print("Negative numbers:", q)

print("Second largest element:", second_largest(list1))