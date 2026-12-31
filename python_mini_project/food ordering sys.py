print(f"{"*"*10} WELCOME TO THALAPPAKATTI BIRIYANI {"*"*10}" )
while True:
  print("\nChoose Category") #category for food
  print("1. Veg")
  print("2. Non veg")
  print("3. That's it")

  menu = input("\nEnter your choice: ")
  print(f"{"*"*10} SPECIAL MENU {"*"*10}" )

  if menu == "1":#veg menu
    print("\nVeg Recipes")
    print("1. Veg Fried Rice")
    print("2. Veg Biriyani")

    food = input("Selected Food: ")
    if food == "1":
      dish = "Veg Fried Rice"
      price = 120
    elif food == "2":
      dish = "Veg Biriyani"
      price = 200
    else:
      print("Sorry Invalid choice please order the choice 1/2")

  elif menu == "2":# non veg menu
    print("\nNon Veg Recipes")
    print("1. Prawn Fried Rice")
    print("2. Chicken Biriyani")

    food = input("Selected Food: ")
    if food == "1":
      dish = "Prawn Fried Rice"
      price = 300
    elif food == "2":
      dish = "Chicken Biriyani"
      price = 450
    else:
      print("Sorry Invalid choice please order the choice 1/2")

  elif menu == "3":#order over
    print("That's it")
    break

  else:
    print("Invalid food choice")
    break

  print(f"\n{"*"*10} BILLING SECTION {"*"*10}" )

  if price > 0:
    print(dish)
    print(price)
    quantity = int(input("Enter your quantity: ")) #quantity calculate the price
    total_price = price * quantity
    print("Total Billing Amount: ",total_price)

  print(f"\n{"*"*10} OFFERS {"*"*10}" )
  if total_price >500: #discount 10 percentage
    discount = total_price * 10/100
    print("Discount Amount: ",discount)
    final_price = total_price - discount
    print("Final cost: ",final_price)
  else:
    print("Sorry no discount")

  print(f"\n{"*"*10} CONFIRMATION ORDER {"*"*10}" )
  confirmation = input("Do you want to to confirm the order yes/no: ")
  if confirmation == "yes": #order confirmation
    print("Thank You please wait your order is preparing")
  else:
    print("Order Cancelled")
    print("Thank You come again")
  break