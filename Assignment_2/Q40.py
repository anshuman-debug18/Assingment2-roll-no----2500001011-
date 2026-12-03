"""
PYTHON PROGRAMMING ASSIGNMENT 2 - QUESTION 40

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to print all prime numbers within a given range.
"""

start, end = map(int, input("Enter start and end: ").split())
for n in range(max(2, start), end+1):
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: break
    else: print(n, end=" ")
print()
