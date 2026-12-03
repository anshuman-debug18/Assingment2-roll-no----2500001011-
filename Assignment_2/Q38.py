"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 38

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to calculate the sum of digits of a given number.
"""

n = abs(int(input("Enter an integer: ")))
total = 0
while n:
    total += n % 10
    n //= 10
print("Sum of digits =", total)
