def result():
  student_name = input("enter the student name:")
  marks = []
  for a in range(1,4):
    mymark = int(input("enter the marks:"))
    marks.append(mymark)

  total = sum(marks)
  avg = total/3

  print(student_name)
  print(total)
  print(avg)

  if avg >=90:
    print("a grade")
  elif avg >=70:
    print("b grade")
  elif avg >=50:
    print("c grade")
  else:
    print("fail")