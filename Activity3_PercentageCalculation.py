# ----------------------------------------------------
# Activity 3 : Percentage Calculation
# ----------------------------------------------------

print("Enter Marks of 4 Subjects")

math = int(input("Maths : "))
english = int(input("English : "))
science = int(input("Science : "))
hindi = int(input("Hindi : "))

# Calculate total
total = math + english + science + hindi

print("\nTotal Marks :", total)

# Calculate percentage
percentage = (total / 400) * 100

print("Percentage :", percentage, "%")