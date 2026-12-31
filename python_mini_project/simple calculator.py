def calculator():
  num1 = float(input("enter the first number:"))
  num2 = float(input("enter the second number:"))

  print(f"1.addition\n2.subtraction\n3.multiplication\n4.division")

  choice = int(input("enter the choice:"))

  if choice == 1:
    print(num1+num2)
  elif choice == 2:
    print(num1-num2)
  elif choice == 3:
    print(num1*num2)
  elif choice == 4:
    if num2!=0:
      print(num1/num2)
    else:
      print("i cannot divided by zero")
  else:
    print("invalid number")