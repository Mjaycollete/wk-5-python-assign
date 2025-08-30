# ANSWER TO QUESTION 1: Shows class design + inheritance + encapsulation
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"Calling {number} from {self.model}...")

    def info(self):
        print(f"{self.brand} {self.model} with {self.storage}GB storage...")


phone = Smartphone("Samsung", "A21s", 256)
phone.info()
phone.call("09077141049")


class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu_power):
        super().__init__(brand, model, storage)
        self.__gpu_power = gpu_power  

    def play_game(self, game):
        print(f"Playing {game} with GPU power {self.__gpu_power}...")


# Create GamingPhone object outside the class 
gaming = GamingPhone("Asus", "ROG 6", 256, "High-End GPU")
gaming.info()
gaming.play_game("Call of Duty")


# ANSWER TO QUESTION 2: Shows the polymophism
class Vehicle:
    def move(self):
        print("The vehicle is moving.....")

class Car(Vehicle):
    def move(self):
      print("Driving on the road......")


class Plane(Vehicle):
    def move(self):
        print("Flying in the sky......")

class Boat(Vehicle):
    def move(self):
        print("Sailing on water......")


vehicle = [Car(), Plane(), Boat()]  # list of objects
for v in vehicle:                    # iterate over the list, not the class
    v.move()

 