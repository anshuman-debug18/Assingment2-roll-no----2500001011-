"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 02

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate floor division and modulus operators.
"""

a, b = map(int, input("Enter two integers: ").split())
if b:
    print("Floor division:", a//b, "Modulus:", a%b)
else:
    print("Second number cannot be zero.")
