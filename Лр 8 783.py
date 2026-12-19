# Import the datetime class from the datetime module
from datetime import datetime

# Read year, month, and day from the first input line
year, month, day = map(int, input("Enter here year, month, day time:").split())

# Read hours, minutes, and seconds from the second input line
hour, minute, second = map(int, input("Enter here hour, minute, second time:").split())

# Create a datetime object for the specified target date and time
target_date = datetime(year, month, day, hour, minute, second)

# Get the current local date and time
current_date = datetime.now()

# Calculate the absolute time difference (works for both past and future dates)
time_diff = abs(target_date - current_date)

# Extract days and calculate remaining hours, minutes, and seconds
days = time_diff.days
hours, remainder = divmod(time_diff.seconds, 3600)
minutes, seconds = divmod(remainder, 60)

# Print the formatted result
print(f"{days} days, {hours} hours, {minutes} minutes, {seconds} seconds")
