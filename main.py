# Parent class
class Vehicle:
    def __init__(self, seating_capacity):
        self.seating_capacity = seating_capacity

    def fare(self):
        return self.seating_capacity * 100


# Child class
class Bus(Vehicle):
    def __init__(self):
        super().__init__(50)  # Bus seating capacity = 50

    # Override the fare() method
    def fare(self):
        total_fare = super().fare()
        return total_fare + (0.10 * total_fare)


# Create object
bus = Bus()
print("Total Bus Fare:", bus.fare())