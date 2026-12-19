# Import the datetime module to work with dates
import datetime


# Define a function to validate the given day, month, and year
def is_valid_date(day, month, year):
    try:
        # Attempt to create a date object; raises ValueError if the date is invalid
        datetime.date(year, month, day)
        return True
    except ValueError:
        # Return False if the date does not exist in the calendar
        return False


# Read two sets of test inputs (day, month, year) and print the validation result
for _ in range(3):
    d = int(input("Enter a day:"))
    m = int(input("Enter a month:"))
    y = int(input("Enter a year:"))
    print(is_valid_date(d, m, y))
