import calendar

# Ask user for year and month
year = int(input("Enter year: "))
month = int(input("Enter month (1-12, or 0 for full year): "))

if month == 0:
    # Print full year calendar
    print(calendar.calendar(year))
else:
    # Print month calendar
    print(calendar.month(year, month))