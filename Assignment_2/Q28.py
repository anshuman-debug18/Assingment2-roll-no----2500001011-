"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 28

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to check whether a character is a vowel or consonant.
"""

ch = input("Enter one alphabet: ").lower()
if len(ch) != 1 or not ch.isalpha(): print("Please enter one alphabet.")
else: print("Vowel" if ch in "aeiou" else "Consonant")
