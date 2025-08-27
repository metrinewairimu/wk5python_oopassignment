# Assignment 1: Designing my own Class

class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self._storage = storage     
        self.battery = battery      

    def info(self):
        print(f"{self.brand} {self.model} with {self._storage}GB storage and battery at {self.battery}%")

    def charge(self):
        self.battery = 100
        print(f"{self.model} is now fully charged.")

    def use(self, hours):
        usage = hours * 10  
        self.battery -= usage
        if self.battery < 0:
            self.battery = 0
        print(f"{self.model} used for {hours} hours. Battery now at {self.battery}%.")

    # Encapsulation: get and set for storage
    def get_storage(self):
        return self._storage

    def upgrade_storage(self, new_storage):
        if new_storage > self._storage:
            print(f"Upgrading from {self._storage}GB to {new_storage}GB.")
            self._storage = new_storage
        else:
            print("Upgrade must be to a higher storage capacity.")


class SmartphoneWithStylus(Smartphone):
    def __init__(self, brand, model, storage, battery, stylus_type):
        super().__init__(brand, model, storage, battery)
        self.stylus_type = stylus_type

    # Polymorphism: override use method
    def use(self, hours):
        usage = hours * 8  
        self.battery -= usage
        if self.battery < 0:
            self.battery = 0
        print(f"{self.model} (with stylus) used for {hours} hours. Battery now at {self.battery}%.")

    def write_note(self):
        if self.battery <= 0:
            print(f"{self.model} is dead. Cannot write a note.")
        else:
            print(f"{self.model} is writing a note using the {self.stylus_type} stylus.")


phone1 = Smartphone("Tecno", "Note 50", 128, 80)
phone2 = SmartphoneWithStylus("Tecno", "Tecno Camon 40 Pro", 256, 90, "S-Pen")

phone1.info()
phone1.use(3)
phone1.upgrade_storage(256)

print()

phone2.info()
phone2.use(2)
phone2.write_note()
phone2.charge()


#  2: Polymorphism Challenge
class Vehicle:
    def move(self):
        print("The vehicle is moving.")
        
class Car(Vehicle):
    def move(self):
        print("Driving on the road😒")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky👌")

class Boat(Vehicle):
    def move(self):
        print("Sailing on water🤣")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling on a path 😁")
        
       
vehicles = [Car(), Plane(), Boat(), Bicycle()]


for v in vehicles:
    v.move()

        
        
