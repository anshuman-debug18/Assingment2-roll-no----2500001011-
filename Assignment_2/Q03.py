"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 03

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to calculate the remainder without using the modulus operator.
"""

a, b = map(int, input("Enter dividend and divisor: ").split())
if b:
    quotient = a // b
    remainder = a - quotient * b
    print("Remainder =", remainder)
else:
    print("Division by zero is not allowed.")
