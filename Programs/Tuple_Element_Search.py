"""
Write a Python program to accept a tuple of numbers and search for givenn element. Display the position if found; otherwise, display an appropriate message.
"""
tuple1 = eval(input("Enter the numbers seperated by commas:"))
search_ele = int(input("Enter the elment to search:"))
if search_ele in tuple1:
	print("Element found \nindex:",tuple1.index(search_ele))
else:
	print(search_ele,"is not present in tuple!")