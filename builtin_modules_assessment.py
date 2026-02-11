import datetime


#Print today’s date.
print("Today's date is", datetime.date.today())

#Print the current year, month, and day separately.
now = datetime.datetime.now()
print("Current year:", now.year)
print("Current month:", now.month)
print("Current day:", now.day)

#Print the current date and time.
print("Current date and time is", now)

 
#Calculate what date it will be 30 days from today.
future_date = datetime.date.today() + datetime.timedelta(days=30)
print("The date 30 days from today will be", future_date)


import math


print("square root of 81 is", math.sqrt(81))
print("the value of 5 raised to 4 is",math.pow(5,4))
#Display the floor and ceil of 12.9.
print("the floor value of 12.9 is", math.floor(12.9))
print("the ceil value of 12.9 is", math.ceil(12.9))

#Print the values of math.pi and math.e.
print("the value of pi is", math.pi)
print("the value of e is", math.e)

#Calculate the area of a circle with radius 5 using area = math.pi * r * r.
radius = 5
area = math.pi * radius * radius
print("the area of the circle with radius 5 is", area)

import random

#Generate a random number between 1 and 100.
print("Random number between 1 and 100 is" , random.randint(1,100))

#Print a random float between 0 and 1.
print("Random float between 0 and 1 is", random.random())

#Create a list of 5 colors and print one random color.
colors = ['pink','orange','purple','maroon','black']
print("Random color from the list is", random.choice(colors))

#Simulate rolling a dice (number between 1–6).
print("Random dice roll is", random.randint(1, 6))

import os

#Print the current working directory.
print("Current working directory is", os.getcwd())

#List all files and directories in the current directory.
print("Files and directories in the current directory:", os.listdir('.'))

#Create a new directory named 'test_dir'.
os.mkdir('test_dir')                
print("Directory 'test_dir' created.")

#Rename the directory 'test_dir' to 'renamed_dir'.
os.rename('test_dir', 'renamed_dir')
print("Directory 'test_dir' renamed to 'renamed_dir'.")


import statistics

#Given a list of numbers [10, 20, 30, 40, 50], calculate and print the mean, median, and mode.
numbers = [10, 20, 30, 40, 50]
print("Mean of the list is", statistics.mean(numbers))
print("Median of the list is", statistics.median(numbers))



