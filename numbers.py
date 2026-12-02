""" A program which asks the user for a number.
The program then prints out all integer numbers 
greater than zero but smaller than the input. """


#My solution
number = int(input("Upper limit: "))
previous_num = 1

while previous_num < number:
    print(previous_num)
    previous_num += 1