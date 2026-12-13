"""
Write a Python program to create a dictionary containing student names and their marks.Perform the following operations:
•Add a new student record.
•Display all student records.
•Search for a student by name.
•Update the marks of a student.
•Delete a student record.
"""
dic1 = {}
n = int(input("Enter the number of students:"))
for i in range(n):
	names = input(f"Enter the name of student {i+1}:")
	marks = float(input(f"Enter the marks of student {i+1}:"))
	dic1[names] = marks
	
print("The students present:",dic1)

search_name = input("Enter a name to search:")
if search_name in dic1:
	print("The student found:",dic1[search_name] )
update = input("Do you want to update any of the students record? (yes or no):")
if update.lower() == 'yes':
	upstud = input("Enter the name of student to update his/her marks:")
	if upstud not in dic1:
		print("Student not found:")
	upmark = float(input("Enter the new marks:"))
	dic1[upstud] = upmark
	print("Marks updated successfully \n",dic1)
elif update.lower() =='no':
	a = 2
else:
	print("Please enter a correct option:")
deleate = input("Do you want to deleate any student? (yes or no):")
if deleate.lower() == 'yes':
	delst = input("Enter the name of student to deleate a student:")
	if delst not in dic1:
		print(delsit," does not present in the dictionary!!")
	del dic1[delst]
	print("Student deleated successfully \n",dic1)
elif deleate.lower() =='no':
	a = 1
else:
	print("Please enter a correct option")