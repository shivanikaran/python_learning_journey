user_age = int(input("enter your age:"))

if user_age >=18:
  height = float(input("enter your height:"))
  if height >=150:
    print("entry allowed")
  else:
    print("entry not allowed")
else:
  print("your age is below 18 so entry not allowed")