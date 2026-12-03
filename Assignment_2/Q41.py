"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 41

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to print the following pattern using nested loops: * / ** / *** / **** / *****.
"""

for i in range(1, 6):
    for j in range(i): print("*", end="")
    print()
