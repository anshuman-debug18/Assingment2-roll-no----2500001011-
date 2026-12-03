"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 33

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to calculate the sum of the first N natural numbers.
"""

n = int(input("Enter N: "))
if n < 1: print("Enter a positive integer.")
else: print("Sum =", n * (n + 1) // 2)
