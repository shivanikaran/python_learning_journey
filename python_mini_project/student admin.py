namebox = []
markbox = []

while True:
  print("1. Students Details")
  print("2. View Students Details")
  print("3. Search Students List")
  print("4. Remove Name")
  print("5. Exit")

  option = input("Enter the choice: ")

  if option == "1":
    print("\n========== STUDENTS DETAILS ==========")
    student_name = input("Enter the student name: ")
    marks = int(input("Enter the marks: "))
    namebox.append(student_name)
    markbox.append(marks)
    
  elif option == "2":
    print("\n========== VIEW STUDENTS DETAILS ==========")
    for i in range(len(namebox)):
      print(namebox)
      print(markbox)

      if marks >= 50:
        print("You are 'Pass'")
      else:
        print("You are 'Fail'")
  
  elif option == "3":
    print("\n========== SEARCH STUDENTS LIST ==========")

    name = input("\nEnter the name: ")

    if name in namebox:
      print("Student name is Found")
    else:
      print("Student name is Not Found")

  elif option == "4":
    print("\n========== REMOVE NAME ==========")

    name = input("Enter the name: ")

    if name in namebox:
      namebox.remove(name)
      print(namebox)

  elif option == "5":
    print("\n========== EXIT ==========")
    print("Thank You")
    break

  else:
    print("Invalid choice")
    break