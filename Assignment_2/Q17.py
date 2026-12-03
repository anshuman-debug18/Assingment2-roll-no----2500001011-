"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 17

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to check whether a number is even or odd using a bitwise operator.
"""

n = int(input("Enter an integer: "))
print("Even" if (n & 1) == 0 else "Odd")
