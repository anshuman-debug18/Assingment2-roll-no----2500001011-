"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 29

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to check whether a number is divisible by 5 and 11.
"""

n = int(input("Enter an integer: "))
print("Divisible by both 5 and 11" if n % 5 == 0 and n % 11 == 0 else "Not divisible by both")
