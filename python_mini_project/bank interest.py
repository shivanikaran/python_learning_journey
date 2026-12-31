principle = 0
interest_rate = 0
time = 0

while True: 
  principle = float(input("enter the principle amount:")) #ask user for principle amount

  if principle <=0: #condition to check if principle is less than or equal to zero
    print("principle cant't be less than or equal to zero")
  else:
    break

while True:
  interest_rate = float(input("enter the interest rate:")) #ask user for interest rate
  if interest_rate <=0: #condition to check if interest rate is less than or equal to zero
    print("interest rate can'be less than or equal to zero")
  else:
    break

while True:
  time = int(input("enter the time in year:"))#ask user for time in year
  if time <=0:#condition to check if time is less than or equal to zero
    print("time can'be less than or equal to zero")
  else:
    break

total = principle * pow((1+interest_rate/100),time)
print(f"balance after {time} year/s: £{total:.2f}")