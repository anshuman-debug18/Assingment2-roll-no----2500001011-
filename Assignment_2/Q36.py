"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 36

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to reverse a given integer using a while loop.
"""

n = abs(int(input("Enter an integer: ")))
reverse = 0
while n:
    reverse = reverse * 10 + n % 10
    n //= 10
print("Reversed integer =", reverse)
