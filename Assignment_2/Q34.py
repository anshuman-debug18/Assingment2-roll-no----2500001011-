"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 34

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to calculate the factorial of a given number using a loop.
"""

n = int(input("Enter a non-negative integer: "))
if n < 0: print("Factorial is not defined for negative integers.")
else:
    result = 1
    for i in range(1, n+1): result *= i
    print("Factorial =", result)
