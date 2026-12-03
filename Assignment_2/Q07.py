"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 07

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to calculate the result of an arithmetic expression using multiple operators.
"""

a, b, c = map(float, input("Enter a, b, c: ").split())
result = a + b * c ** 2 - (a / c if c else 0)
print("Expression result =", result)
