class Vehicle:

    def __init__(self):
        print("Welcome on this Vehicle")
       

class Bus:
    
    def __init__(self,fare):
        self.fare = fare
        print("Welcome aboard the bus!")



obj = Bus(10)
print("$",obj.fare," Please!")
