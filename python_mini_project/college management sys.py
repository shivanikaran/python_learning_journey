print("~ "*10)
print("********** WELCOME TO INTERNATIONAL UNIVERSITY OF AMERICA **********")
print("~ "*10)

while True:
    print("1. Student Admission") #display menu
    print("2. Course Selection")
    print("3. Fee Payment")
    print("4. Student Details")
    print("5. Exit")

    option = input("\nSelect an option within 1-5: ")
    if option == "1": #1. student admission
        student_name = input("Enter student name: ") #ask students for details
        student_age = int(input("Enter student age: "))
        student_percentage = float(input("Enter student percentage: "))
        if student_age >= 18 and student_percentage >= 75: #check if student is eligible for admission
            print(f"Congratulations {student_name}, you are eligible for admission.")
        else:
            print(f"Sorry {student_name}, you are not eligible for admission.")
            break #exitif student is not eligible

    elif option == "2": #2. course selection
        print("\nAvailable courses:") 
        print("1. Computer Science - $53.73")
        print("2. Information Technology - $50.00")
        print("3. Electronics - $45.00")
        print("4. Mechanical - $40.00")

        course = input("Select a course within (1-4): ") #ask students
        if course == "1":
            selected_course = "Computer Science"
            total_fee = 53.73
        elif course == "2":
            selected_course = "Information Technology"
            total_fee = 50.00
        elif course == "3":
            selected_course = "Electronics"
            total_fee = 45.00
        elif course == "4":
            selected_course = "Mechanical"
            total_fee = 40.00
        else:
            print("Invalid course selection.")
            continue #ask for course selection again
        print(f"You have selected {selected_course}. Total fee is ${total_fee}.")

        paid_amount = float(input("Enter amount already paid: ")) #ask students already paid amount
        pending_amount = total_fee - paid_amount 

    elif option == "3": #3. fee payment
        if selected_course == "":
            print("\nPlease select a course first.")
            continue #ask for course selection first 
        else:
            print(f"\nTotal fee for {selected_course} is ${total_fee}.")
            print(f"Amount already paid: ${paid_amount}.")
            print(f"Pending amount: ${pending_amount}.")
            payment = float(input("Enter payment amount: ")) #ask students for payment
        if payment > 0 and payment <= pending_amount:
                paid_amount += payment
                pending_amount -= payment
                print(f"Payment of ${payment} successful. Remaining pending amount: ${pending_amount}.")
        else:
                print("Payment exceeds pending amount. Please enter a valid amount.")           
        
            
    elif option == "4": #4. student details
        if student_name == "":
            print("\nNo student details available. Please complete admission first.")
            continue #ask for student admission first
        else:
            print("\n********** Student Details **********")
            print(f"Name: {student_name}")
            print(f"Age: {student_age}")
            print(f"Percentage: {student_percentage}")
            print(f"Selected Course: {selected_course}")
            print(f"Total Fee: ${total_fee}")
            print(f"Amount Paid: ${paid_amount}")
            print(f"Pending Amount: ${pending_amount}")

    elif option == "5": #5. exit
        print("Thank you!")
        break #exit the program

    else:
        print("Invalid option. Please select a valid option within 1-5.")