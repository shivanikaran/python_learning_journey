print(f"{"≈"*10} ELECTRICITY BILL CALCULATOR {"≈"*10}")
while True:
  print("\n1. Customer Details")
  print("2. Electricity Unit And Cost")
  print("3. Calculate Electricity Bills")
  print("4. Final Bill")
  print("5. Exit")


  choice = input("Enter your choice within 1-5: ")

  if choice == "1": #1. customer details
    print(f"\n{"*"*5} CUSTOMER DETAILS {"*"*5}")
    customer_name = input("Enter the customer name: ") #get customer details and unit consumed
    unit = int(input("Enter electricity units consumed: "))
    print(f"Customer name is {customer_name} and electricity consumed in {unit}")

  elif choice == "2": #2. electricity units and cost
    print(f"\n{"*"*5} ELECTRICITY UNITS AND COST {"*"*5}")
    print("1. First 100 Units -₹2/unit") #display the amount
    print("2. Next 100 Units -₹3/unit")
    print("3. Above 100 Units -₹5/unit")

  elif choice == "3": #3.calculate electricity bills
    if unit<=100:
       bill = unit*2 #calculate the bill
    elif unit>100 and unit<=200:
      bill = unit*3
    elif unit >200:
      bill = unit*5
    else:
      print("Invalid unit try again later")
      break

  elif choice == "4": #4. final bill show
    print(f"\n{"*"*5} FINAL BILL {"*"*5}")
    print("Customer Name: ",customer_name) #display final result
    print("Unit Consumed: ",unit)
    print("Bill Amount: ",bill)

  elif choice == "5": #5. exit
    print("Thank you")
    break

  else:
    print("Invalid choice select the correct choice") #incorrect choice
    break
