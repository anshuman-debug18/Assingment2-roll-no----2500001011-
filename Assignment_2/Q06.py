"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 06

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate the difference between / and // operators.
"""

a, b = map(float, input("Enter two numbers: ").split())
if b:
    print("a / b =", a/b)
    print("a // b =", a//b)
else:
    print("Cannot divide by zero.")
