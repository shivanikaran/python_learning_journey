from abc import ABC,abstractmethod 
class atm:
  @abstractmethod
  def withdraw(self):
    print("withdraw me")

class miniatm(atm):
  def withdraw(self):
    bal = 5000
    pin = 1234

    for i in range(3):
      userpin = int(input("pin:")) #ask user pin
      if userpin == pin: #compare two pin
        print("access granted")
        amt = int(input("enter amt:")) #ask user amount
        if amt <= bal: #check if amount is less than or equal to balance
          bal = bal-amt
          print("withdraw successfully")
          print(bal)
        else:
          print("insufficient fund")
        break
      else:
        print("wrong pin")
    else:
      print("you cant access now 3 times over its going to blocked") 

real = miniatm() #create an object of the derived class
real.withdraw()