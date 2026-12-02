""" a program which prints out all the even numbers between two and thirty, using a loop. 
Print each number on a separate line."""

#My Solution

number = 2

while number > 1 and number < 31:
    if number % 2 == 0:
        print(number)
    number += 2