"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 42

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to print the following number pattern using nested loops: 1 / 12 / 123 / 1234 / 12345.
"""

for i in range(1, 6):
    for j in range(1, i+1): print(j, end="")
    print()
