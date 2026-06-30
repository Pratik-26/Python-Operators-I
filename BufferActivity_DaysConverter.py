# ----------------------------------------------------
# Buffer Activity : Convert Days
# ----------------------------------------------------

days = int(input("Enter number of days: "))

years = days // 365
remaining = days % 365

weeks = remaining // 7
remaining_days = remaining % 7

print("\nYears :", years)
print("Weeks :", weeks)
print("Days :", remaining_days)