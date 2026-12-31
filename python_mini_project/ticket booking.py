print(f"{"="*10} WELCOME TO REDBUS {"="*10}")
print("\nBUS AND TRAIN TICKET BOOKING")
print("1. Bus Ticket")
print("2. Train Ticket")

choice = input("\nEnter the choice: ")
if choice == "1":
  travel = "Bus"
  print("1. SETC Bus")
  print("2. Volvo AC")
  print("3. Sleeper")

  option = input("\nEnter your choice within 1-3: ")
  if option == "1":
    print("SETC Bus")
  elif option == "2":
    print("Volvo AC")
  elif option == "3":
    print("Sleeper")
  else:
    print("Invalid choice")

elif choice == "2":
  travel = "Train"
  print("1. Chennai Express")
  print("2. Vande Bharat Express")
  print("3. Mannai Express")

  option = input("\nEnter your choice within 1-3: ")
  if option == "1":
    print("Chennai Express")
  elif option == "2":
    print("Vande Bharat Express")
  elif option == "3":
    print("Mannai Express")
  else:
    print("Invalid choice")

else:
  print("Invalid choice")
  exit()

name = input("\nEnter full name: ")
source = input("Enter starting point: ")
desination = input("Enter desination point: ")
date = input("Enter travel date: ")

vehicle = input("\nSelect your Bus/Train class within 1-3: ")

if vehicle == "1":
  class_name = "First Class"
elif vehicle == "2":
  class_name = "second Class"
elif vehicle == "3":
  class_name = "Third Class"
else:
  print("Invalid choice")
  exit()

print("\n1. Sleeper - ₹800")
print("2. AC - ₹1000")
print("3. General - ₹300")

seat = input("Select seat type: ")

if seat == "1":
  seat_type = "Sleeper"
  price = 800
elif seat == "2":
  seat_type = "AC"
  price = 1000
elif seat == "3":
  seat_type = "General"
  price = 300
else:
  print("Invalid choice")
  exit()

ticket = int(input("\nEnter number of ticket: "))
available_seat = 10

if ticket>0 and ticket <= available_seat:
  total_amount = price * ticket
  print("Total Amount: ",total_amount)

  confirm = input("\nConfirm booking yes/no: ")
  if confirm == "Yes":
    payment = input("payment yes/no: ")

    if payment == "Yes":
      print("\nBOOKING SUCCESSFULLY")
      print("Passenger Name: ",name)
      print("Travel Type: ",travel)
      print("From: ",source)
      print("To: ",desination)
      print("Date: ",date)
      print("Service: ",class_name)
      print("Seat type: ",seat_type)
      print("Number of Tickets: ",ticket)
      print("Total Amount: ",total_amount)
    else:
      print("Payment Failed")
  else:
    print("Booking Cancelled")
else:
  print("Seats Not Available")
print("\nThank you for visiting our page")