#Exercise time tracker
#This program calculates the total hours you have exercised this week.

#Welcome message
print('Welcome to my python assignment!')

#User input
hours = input('How many hours did you exercise this week?')

#Error handling - if user inputs a non numerical response, the program will ask for them to enter a number
try:
    hours = float(hours)
except ValueError:
    print('Please enter a valid number')
    exit()

#Calculations for hours a week
weekly_hours = hours * 7

#Displays results
print(f"You have exercised {weekly_hours} hours this week!")