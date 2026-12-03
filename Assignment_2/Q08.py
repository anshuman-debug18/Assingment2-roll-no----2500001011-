"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 08

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to swap two numbers using arithmetic operators.
"""

a, b = map(int, input("Enter two integers: ").split())
a = a + b
b = a - b
a = a - b
print("After swapping:", a, b)
