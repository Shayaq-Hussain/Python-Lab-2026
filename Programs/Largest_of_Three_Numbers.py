#Largest Of Three numbers
#Write a Python programs to accept three numbers and find the largest among them using conditional statements
num1 = int(input("Enter the first number: ")) 
num2 = int(input("Enter the second number: ")) 
num3 = int(input("Enter the third number: ")) 
largest = num1
if num2 > largest:
  largest = num2
if num3 > largest:
  largest = num3
print(" The largest number is:", largest) 
