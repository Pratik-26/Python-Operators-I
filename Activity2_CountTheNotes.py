# ----------------------------------------------------
# Activity 2 : Count the Notes
# ----------------------------------------------------

# Take amount from user
amount = int(input("Enter withdrawal amount: "))

# Calculate notes
note100 = amount // 100
remaining = amount % 100

note50 = remaining // 50
remaining = remaining % 50

note10 = remaining // 10

# Display result
print("\n100 Rupee Notes :", note100)
print("50 Rupee Notes  :", note50)
print("10 Rupee Notes  :", note10)