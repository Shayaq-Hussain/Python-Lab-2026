"""
Write a Menu Driven Python program to accept string and perform the following operations:
•Display its length. 
•Convert it into uppercase. 
•Convery it into lowercase. 
•Reverse the string. 
"""
st = input("Enter a string:")
print("Original string:", st) 
print("Length of the string:", len(st))
print("Uppercase string:",st.upper())
print("Lowercase string:",st.lower())
print ("Reversed string:",st[::-1])
