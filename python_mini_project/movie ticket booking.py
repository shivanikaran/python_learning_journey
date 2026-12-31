customer_name = input("Enter full name: ")#ask user
customer_age = int(input("Enter your age: "))

print("\n Ticket Category")#ticket category
print("1. Normal - ₹150")
print("2. Premium - ₹250")
print("3. Recliner - ₹350")

choice = input("Enter your choice: ")

if choice == "1":#1. Normal
  class_type = "Normal"
  price = 150
  if customer_age <12:
    discount = price * 0.20
    total_amount = price - discount
  else:
    total_amount = price

elif choice == "2":#2.premium
  class_type = "Premium"
  price = 250
  if customer_age < 12:
    discount = price * 0.20
    total_amount = price - discount
  else:
    total_amount = price

elif choice == "3":#3.recliner
  class_type = "Recliner"
  price = 350
  if customer_age <12:
    discount = price * 0.20
    total_amount = price - discount
  else:
    total_amount = price

else:
  print("\nInvalid choice")
  print("Thank you")
  exit()

print("\nName: ",customer_name)#display the details
print("Age: ",customer_age)
print("Class: ",class_type)
print("Price: ",price)
print("Discount Amount: ",discount)
print("Total Amount: ",total_amount)
print("Thank you")