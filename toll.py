class Vehicle:
    def __init__(self, plate_number):
        self.plate_number = plate_number
        self.vehicle_type = "Generic"
        self.fee = 0.0

class Car(Vehicle):
    def __init__(self, plate_number):
        super().__init__(plate_number)
        self.vehicle_type = "Car"
        self.fee = 5.00

class Truck(Vehicle):
    def __init__(self, plate_number, axles):
        super().__init__(plate_number)
        self.vehicle_type = "Truck"
        self.axles = axles
        self.fee = 10.00 + (axles * 2.50)

class TollBooth:
    def __init__(self, station_name):
        self.station_name = station_name
        self.total_revenue = 0.0
        self.vehicle_count = 0

    def process_vehicle(self, vehicle):
        self.total_revenue += vehicle.fee
        self.vehicle_count += 1
        print(f"--- Receipt: {self.station_name} ---")
        print(f"Vehicle: {vehicle.vehicle_type} [{vehicle.plate_number}]")
        print(f"Fee: ${vehicle.fee:.2f}")
        print("-" * 30 + "\n")

    def display_stats(self):
        print(f"=== {self.station_name} Summary ===")
        print(f"Total Vehicles: {self.vehicle_count}")
        print(f"Total Revenue:  ${self.total_revenue:.2f}")
        print("=" * 30 + "\n")

booth = TollBooth("Main Plaza")

v1 = Car("ABC-123")
v2 = Truck("XYZ-789", axles=3)

booth.process_vehicle(v1)
booth.process_vehicle(v2)
booth.display_stats()