"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 46

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to print numbers from 1 to 20 while skipping multiples of 3 using continue.
"""

for n in range(1, 21):
    if n % 3 == 0: continue
    print(n, end=" ")
print()
