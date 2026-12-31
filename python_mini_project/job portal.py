print("="*20)
print("WELCOME TO JOB PORTAL")
print("="*20)

degree1 = "B Tech" #degree for job eligibility
degree2 = "BSc"
degree3 = "BCA"
degree4 = "Any Degree"

while True:
  print("\n1. Job Seeker Registration")
  print("2. View Application Jobs")
  print("3. Apply for Job")
  print("4. Check Application Status")
  print("5. Exit")

  choice = input("Enter your choice: ")
  if choice == "1": #1. job seeker registration
    print(f"\n{"="*10} WELCOME TO JOB PORTAL {"="*10}")
    name = input("Enter your name: ") #user details for registration
    email = input("Enter your Email Address: ")
    phone = int(input("Enter your Phone Number: "))
    qualification = input("Enter your Qualification: ")
    experience = int(input("Enter your Experience: "))
    print("Registraton Successful")

  elif choice == "2":#2. view application jobs
    print(f"\n{"="*10} VIEW THE AVAILABLE JOB OPENINGS {"="*10}")
    print("101 - Python Developer - BTech/BSc - ₹25000")#details of the jobs available
    print("102 - Data Analyst - Any Degree - ₹30,000")
    print("103 - Java Developer - B Tech/BCA - ₹28,000" )
    print("104 - HR Executive - Any Degree - ₹20,000")
    print("105 - Software Tester - B Tech/BCA - ₹22,000")

  elif choice == "3":#3. apply for job
    print(f"\n{"="*10} APPLY FOR A JOB {"="*10}")
    id = int(input("Enter your job ID: "))
    qualification = input("Enter your qualification: ") #ask user
    if id == 101 and qualification == (degree1 or degree2):
      print("You are eligible and accept the application")
    elif id == 102 and qualification == degree4:
      print("You are eligible and accept the application")
    elif id == 103 and qualification == (degree1 or degree3):
      print("You are eligible and accept the application")
    elif id == 104 and qualification == degree4:
      print("You are eligible and accept the application")
    elif id == 105 and qualification == (degree1 or degree3):
      print("You are eligible and accept the application")
    else:
      print("Invalid ID and qualification")

    while(id >= 101 <= 105) and qualification == (degree1 or degree2) or degree4 or (degree1 or degree3):
      print("Your application ID got generated, ID is APPID" + str(id))
      print("Your Application submitted Successfully")
      break

  elif choice == "4":#4. check application status
    print(f"\n{"="*10} CHECK APPLICATION STATUS {"="*10}")
    id = int(input("Enter your Application ID: "))
    if id>=101 <=105:
      print("You have applied for this job and it is currently under review")
    else:
      print("You have entered wrong ID")

  elif choice == "5":#5. exit
    print(f"\n{"="*10} EXIT {"="*10}")
    print("\nThank you")
    break

  else:
    print("\nInvalid choice")
    break