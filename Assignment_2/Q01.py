"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 01

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to perform addition, subtraction, multiplication and division on two numbers.
"""

a, b = map(float, input("Enter two numbers: ").split())
print("Addition:", a+b, "Subtraction:", a-b, "Multiplication:", a*b)
print("Division:", a/b if b else "undefined (division by zero)")
