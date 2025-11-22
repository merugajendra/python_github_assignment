print('Welcome to my python assignment!')
hours = input('How many hours did you exercise this week?')
hours = float(hours)
try:
    hours = float(hours)
except ValueError:
    print('Please enter a valid number')
    exit()
weekly_hours = hours * 7
print(f"You have exercised{weekly_hours}hours this week!")