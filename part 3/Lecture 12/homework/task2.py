class Array:
    def __init__(self):
        self.list=["","","",""]
    def store_car(self,car,spot):
        if spot>3:
            print("Slot does not exist")
        elif spot<0:
            print("Slot canot be negative")
        else:
            print(f"Parked car {car} into slot {spot}")
            self.list[spot]=car
park=Array()
requests=int(input())
for a in range(requests):
    spot=int(input())
    car=int(input())
    park.store_car(car,spot)
print(park.list)