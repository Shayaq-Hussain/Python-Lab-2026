"""
Write a Python program to accept a sentence and perform the following operations:
•Count the number of words in the sentence.
•Find the longest word in the sentence.
•Display the sentence in reverse order.
"""
st = input("Enter a sentence:")
list1 = st.split()

longest = ""

for i in list1:
    if len(i) > len(longest):
        longest = i

reverse = st[::-1]

print("Number of words in the sentence is:", len(list1))
print("Longest word is:", longest)
print("Original sentence:", st)
print("Reversed sentence:", reverse)