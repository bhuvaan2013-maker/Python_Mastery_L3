class Vehicle:
    def __init__(self,registration_number,brand,model,price_per_day):
        self.registration_number=registration_number
        self.brand=brand
        self.model=model
        self.price_per_day=price_per_day
        self.availability=True
    def setRegistration(self,new):
        self.registration_number=new
    def getRegristation(self):
        return self.registration_number
    def setbrand(self,new):
        self.brand=new
    def getbrand(self):
        return self.brand
    def setmodel(self,new):
        self.model=new
    def getmodel(self):
        return self.model
    def setprice(self,new):
        self.price_per_day=new
    def getRegristation(self):
        return self.registration_number
    def display_details(self):
        print(f"Registration number: {self.registration_number}")
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Price per day: {self.price_per_day}")
    def calculate_rent(self,days):
        self.rent=self.price_per_day*days
        self.availability=False
class Car(Vehicle):
    def __init__(self,registration_number,brand,model,price_per_day,number_of_seats):
        super().__init__(registration_number,brand,model,price_per_day)
        self.number_of_seats=number_of_seats
    def calculate_rent(self,days):
        tuff=super().calculate_rent(days)
        tuff=+ 500
class Bike(Vehicle):
    def __init__(self,registration_number,brand,model,price_per_day,engine_capacity):
        super().__init__(registration_number,brand,model,price_per_day)
        self.engine_capacity=engine_capacity
    def calculate_rent(self,days):
        tuff=super().calculate_rent(days)
        tuff=+ 200
class Truck(Vehicle):
    def __init__(self,registration_number,brand,model,price_per_day,load_capacity):
        super().__init__(registration_number,brand,model,price_per_day)
        self.load_capacity=load_capacity
    def calculate_rent(self,days):
        tuff=super().calculate_rent(days)
        tuff=+ 1000
class Customer:
    def __init__(self,customer_id,name,phone_number):
        self.customer_id=customer_id
        self.name=name
        self.phone_number=phone_number
    def display_details(self):
        print(f"Customer ID: {self.customer_id}")
        print(f"Name: {self.name}")
        print(f"Phone Number: {self.phone_number}")
    def rent_vehicle(self,type):
        if type.lower()=="car":
            print(f"Car rented")
        elif type.lower()=="bike":
            print(f"Bike rented")
        elif type.lower()=="truck":
            print(f"Truck rented")
        else:
            print("Invalid choice")
class RentalManager:
    def __init__(self,vehicle:list[Vehicle],customer:list[Customer]):
        self.vehicles=vehicle.copy()
        self.customer=customer.copy()
        self.records=[]
    def add_vehicle(self,vehicle):
        if isinstance(vehicle,Truck or Bike or Car):
            self.vehicles.append(vehicle)
        else:
            print("Needs to be a vehicle class")
    def register_customer(self,customer):
        if isinstance(customer,Customer):
            self.customer.append(customer)
        else:
            print(f"Needs to be a customer class")#
    def display_available_vehicles(self):
        for a in range(self.vehicles):
            if a.availability==True:
                print(a.display_details())
            else:
                pass
    def rent_vehicle(self,customer_id,registration_number,days):
        for a in range(self.customer):
            if a.customer_id==customer_id