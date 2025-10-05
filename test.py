import calendar

# Display all month names
print("List of all months:\n")
for month in calendar.month_name:
    if month:  # skip the empty first element
        print(month)
