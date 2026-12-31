print("i decided to go out and check the weather report and make your scheduled")
temp = float(input("enter your temperature range:"))
is_raining = input("your current situation:(True/False):")

if temp<5 and is_raining:
  print(f"{temp}°c is raining and stay inside if you can.")
elif temp>=6 and temp<=9 or is_raining == True:
  print(f"{temp}°c is raining and go out only if necessary.")
elif temp>=10 and temp<=19 or is_raining == True:
  print(f"{temp}°c is raining and go out with good rain gear.")
elif temp>=25 and temp<=20 or is_raining == True:
  print(f"{temp}°c is not raining and perfect time for go out")
elif temp>=26 and temp<=30 or is_raining == False:
  print(f"{temp}°c is not raining and excellent weather for the beach,parks and swimming")
else:
  print(f"{temp}°c is not raining and go out with caution great for relaxing by a pool or beach but bad for heavy exercise")