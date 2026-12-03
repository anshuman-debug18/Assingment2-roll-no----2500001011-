"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 25

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to check whether a given year is a leap year.
"""

year = int(input("Enter year: "))
leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
print("Leap year" if leap else "Not a leap year")
