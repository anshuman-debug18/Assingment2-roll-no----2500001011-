"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 43

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to print a multiplication table from 1 to 10 using nested loops.
"""

for i in range(1, 11):
    for j in range(1, 11): print(f"{i*j:4}", end="")
    print()
