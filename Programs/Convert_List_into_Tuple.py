"""
Write a python program to accept n elements into a list, convert the list into a tuple and display both
"""
elem = input("Entet the elements seperated by commas:")
list1 = elem.split(',')
tuple1 = tuple(list1)
print("Given list:",list1)
print("Converted to tuple:",tuple1)