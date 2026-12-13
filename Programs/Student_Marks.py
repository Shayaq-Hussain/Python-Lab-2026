"""
Write a Python program to accept the names and marks of five students in a dictionary and perform the following operations using user-defined functions:
•Display all student names and marks.
•Find the student who scored the highest marks.
•Calculate and display the average marks.
•Display the names of students who scored above the average marks.
"""

def highmarks(a):
	list1 = a.values()
	high = max(list1)
	for key, value in a.items():
		if value == high:
			print("The student with highest marks is:",key)
			print("The highest marks is:",value)

def avgmark(a):
	list1 = a.values()
	tot = sum(list1)
	global avg
	avg = tot/5
	print("The average marks is:",avg)
	
def abavg(a):
	list2 = []
	
	for key, value in a.items():
		if value > avg:
			list2.append(key)
	print("The students above average:",list2)
	
dic1 = {}
for i in range(5):
	names = input(f"Enter the name of student {i+1}:")
	marks = int(input(f"Enter the marks of student {i+1}:"))
	dic1[names] = marks
print(dic1)
highmarks(dic1)
avgmark(dic1)
abavg(dic1)