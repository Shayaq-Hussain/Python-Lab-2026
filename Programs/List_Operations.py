"""
Write a Menu Driven Python program to accept n numbers into a list and perform the following operations:

•Display all elements
•Find the largest and smallest elemnt:
•Calculate the sum of all elemnts.
•Display the list in aascending order.

"""	
list1 =eval(input("Enter the numbers of list seperated by commas:"))
list1 = list(list1)
print("Original list:",list1)
print("Largest element:",max(list1))
print("Smallest element:",min(list1))
print("The sum of elemnts:",sum(list1))
list1.sort()
print("List in ascending order:",list1) 