"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 37

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to count the number of digits in a given integer.
"""

n = abs(int(input("Enter an integer: ")))
count = 1 if n == 0 else 0
while n:
    count += 1
    n //= 10
print("Number of digits =", count)
