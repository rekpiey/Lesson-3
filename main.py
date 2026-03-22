number = int(input("Enter a number "))
if number % 2 == 0:
    print("It's an even number")
    if number >10:
        print("It's larger than 10 and is an even number")
else:
    print("It's an Odd number")

weight = int(input("enter your weight in kg "))
height = int(input("Enter your height in meters "))
BMI = weight / height ** 2
if BMI <= 24.9:
    print("You're healthy")
elif BMI < 18:
        print("You're under weight")
else:
    print("You're over weight")

import datetime
print(datetime.datetime.now())
import calendar
print(calendar.calendar(2026))