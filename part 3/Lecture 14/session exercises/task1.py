from datetime import datetime,timedelta
class VehicleNotRegisteredError(Exception):
    pass
class CustomerNotRegisteredError(Exception):
    pass
class NotAvailableError(Exception):
    pass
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
        return self.rent
class Car(Vehicle):
    def __init__(self,registration_number,brand,model,price_per_day,number_of_seats):
        super().__init__(registration_number,brand,model,price_per_day)
        self.number_of_seats=number_of_seats
    def calculate_rent(self,days):
        self.rent=super().calculate_rent(days)
        self.rent+= 500
        return self.rent
class Bike(Vehicle):
    def __init__(self,registration_number,brand,model,price_per_day,engine_capacity):
        super().__init__(registration_number,brand,model,price_per_day)
        self.engine_capacity=engine_capacity
    def calculate_rent(self,days):
        self.rent=super().calculate_rent(days)
        self.rent+= 200
class Truck(Vehicle):
    def __init__(self,registration_number,brand,model,price_per_day,load_capacity):
        super().__init__(registration_number,brand,model,price_per_day)
        self.load_capacity=load_capacity
    def calculate_rent(self,days):
        self.rent=super().calculate_rent(days)
        self.rent+= 1000
class Customer:
    id=1
    def __init__(self,name,phone_number):
        self.customer_id=Customer.id
        Customer.id +=1
        self.name=name
        self.phone_number=phone_number
    def display_details(self):
        print(f"Customer ID: {self.customer_id}")
        print(f"Name: {self.name}")
        print(f"Phone Number: {self.phone_number}")
class RentalManager:
    def __init__(self,vehicle:list[Vehicle],customer:list[Customer]):
        self.vehicles=vehicle.copy()
        self.customer=customer.copy()
        self.records=[]
    def get_customer(self,customer_id):
        for a in self.customer:
            if a.customer_id==customer_id:
                return a
    def get_vehicle(self,registration_number):
        for a in self.vehicles:
            if a.registration_number==registration_number:
                return a
    def add_vehicle(self,vehicle):
        if isinstance(vehicle,Vehicle):
            self.vehicles.append(vehicle)
        else:
            raise ValueError("Needs to be a vehicle class")
    def register_customer(self,customer):
        if isinstance(customer,Customer):
            self.customer.append(customer)
            print(f"Customer id: {customer.id}")
        else:
            raise CustomerNotRegisteredError("Needs to be a customer class")#
    def display_available_vehicles(self):
        for a in self.vehicles:
            if a.availability==True:
                a.display_details()
            else:
                pass
    def rent_vehicle(self,customer_id,registration_number,days):
        a=self.get_vehicle(registration_number)
        if self.get_customer(customer_id)!=None:
            if a!=None:
                a.calculate_rent(days)
                a.availability=False
                rented_date=datetime.now().date()
                due_date=rented_date+timedelta(days)
                history={"Brand": a.brand, 
                        "Model":a.model,
                        "Days": days, 
                        "Rent":a.rent,
                        "Customer id":customer_id,
                        "Registration no.": registration_number,
                        "Rented date": rented_date,
                        "Due date": due_date}
                self.records.append(history)
                return
            else:
                raise VehicleNotRegisteredError("Vehicle not found")
        else:
            raise CustomerNotRegisteredError("Customer not registered")
    def return_vehicle(self,registration_number):
        a=self.get_vehicle(registration_number)
        if a!=None:
            if a.availability==False:
                print("Vehicle returned")
                a.availability=True
                current_date=datetime.now().date()
                loan=self.get_returndate(registration_number)
                if loan["Due date"]>current_date:
                    print("Car is overdue")
                    print("Pay 500 extra for the late fee")
                    loan["Rent"]+=500
            else:
                raise NotAvailableError(f"Vehicle is already availiable")
        else:
            raise VehicleNotRegisteredError("Vehicle not found")
    def get_returndate(self,registration_number):
        for history in self.records:
            if history["Registration no."]==registration_number:
                return history
    def display_rental_history(self):
        for key in self.records:
            print(f"{key}:{self.records[key]}")
def main():
    manager = RentalManager([],[])

    while True:
        print("\n" + "=" * 40)
        print("       VEHICLE RENTAL MANAGEMENT")
        print("=" * 40)
        print("\n1. Add Vehicle")
        print("2. Register Customer")
        print("3. Display Available Vehicles")
        print("4. Rent a Vehicle")
        print("5. Return a Vehicle")
        print("6. Display Rental History")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            v_type = input("Enter vehicle type (Car/Bike/Truck): ").strip().lower()
            reg = input("Enter registration number: ").strip()
            brand = input("Enter brand: ").strip()
            model = input("Enter model: ").strip()
            try:
                price = float(input("Enter price per day: "))
                if v_type == "car":
                    seats = int(input("Enter number of seats: "))
                    manager.add_vehicle(Car(reg, brand, model, price, seats))
                elif v_type == "bike":
                    cc = int(input("Enter engine capacity (cc): "))
                    manager.add_vehicle(Bike(reg, brand, model, price, cc))
                elif v_type == "truck":
                    load = float(input("Enter load capacity (tons): "))
                    manager.add_vehicle(Truck(reg, brand, model, price, load))
                else:
                    print("Invalid vehicle type.")
            except ValueError:
                print("Invalid numeric input. Vehicle not added.")
            except VehicleNotRegisteredError as v:
                print(v)

        elif choice == "2":
            cid = input("Enter customer ID: ").strip()
            name = input("Enter customer name: ").strip()
            phone = input("Enter phone number: ").strip()
            try:
                manager.register_customer(Customer(cid, name, phone))
            except CustomerNotRegisteredError as c:
                print(c)
        elif choice == "3":
            print("\n--- Available Vehicles ---")
            manager.display_available_vehicles()

        elif choice == "4":
            cid = input("Enter customer ID: ").strip()
            reg = input("Enter vehicle registration number: ").strip()
            try:
                days = int(input("Enter number of rental days: "))
                if days <= 0:
                    print("Days must be greater than 0.")
                else:
                    try:
                        manager.rent_vehicle(cid, reg, days)
                    except VehicleNotRegisteredError as v:
                        print(v)
                    except CustomerNotRegisteredError as c:
                        print(c)
            except ValueError:
                print("Invalid number of days.")

        elif choice == "5":
            reg = input("Enter vehicle registration number to return: ").strip()
            try:
                manager.return_vehicle(reg)
            except NotAvailableError as n:
                print(n)

        elif choice == "6":
            print("\n--- Rental History ---")
            manager.display_rental_history()

        elif choice == "7":
            print("Exiting system. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7")

main()