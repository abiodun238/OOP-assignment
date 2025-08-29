#parent class
class Device:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def device_info (self):
        return f"{self.brand}{self.model}" 

# the child class inherent from the parent class 

class Smartphone(Device):
    def __init__(self,model,brand,storage,battery):

        super().__init__(brand,model) #inherinting from device
       self.storage = storage
       self.battery = battery

    def make_call(self,number):
    return f"calling {number} from {self.device_info()}..."

    def charge(self,amount):
        self.battery = min(100, self.battery + amount)
        return f"Battery charged to {self.battery}%"
   
    def phone_info(self):
        return f"{self,device_info()} | storage: {self.storage}GB | Battery:{self.battery}%"
   
#    cretaing objects

phone1 = Smartphone("Apple","iphone 14",128,74)

phone2 = Smartphone("Samsung","Galaxy 523",258,30)

print(phone1.phone_info())
print(phone1.make_call("0801234378"))

print(phone1.charge(20))

print(phone2.phone_info())


# Acitivity 2 polymorphism

class Vehicle:
    def move(self):
        pass 

class Car(Vehicle):
    def move(self):
        return "Driviing on the road"

class Boat(vehicle):
    def move(self):
        return " Sailing on the water"

# testing polymorphism
vehicles = [Car(),Boat()]

for v in vehcles: 
    print(v.move())