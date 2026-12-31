mobile_number = input("Enter your mobile number: ")#ask user
print("\nRecharge Plans")
print("1. 199 - 28 days")
print("2. 299 - 56 days")
print("3. 399 - 84 days")

plan = input("Select the plan within 1-3: ")
if plan == "1":
    plans = "Plan 1"
    amount = 199
    days = "28 days"
    data = "1GB per day"

elif plan == "2":
    plans = "Plan 2"
    amount = 299
    days = "56 days"
    data = "2GB per day"

elif plan == "3":
    plans = "Plan 3"
    amount = 399
    days = "84 days"
    data = "3GB per day"

else:
    print("Invalid choice")
    exit()

print("\nMobile Number: ",mobile_number)
print("Plan: ",plans)
print("Amount: ",amount)
print("Days: ",days)
print("Data: ",data)

