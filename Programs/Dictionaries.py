"""
Write a Python program to create a dictionary containing the names of five subjects and their marks.Calculate and display the total and average marks.
"""
dic1 = {'Chemistry':40,'Physics':86,'Biology':83,'Maths':45,'Computer Science':74}

print("Total marks:",sum(dic1.values()))
print("Average marks:",(sum(dic1.values()))/5)