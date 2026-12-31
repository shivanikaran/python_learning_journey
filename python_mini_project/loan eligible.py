application_name = input("Enter full name: ")#ask user
age = int(input("Enter the age: "))
monthly_salary = float(input("Enter your salary: "))

if age >=21:#age must be 21 or above to be eligible for loan
  if monthly_salary >= 25000:
    print("You are eligible for loan")
  else:
    print("You are not eligible for loan")
else:
  print("your age must be in 21 or above")