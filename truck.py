from vehicle import Vehicle

class Truck(Vehicle):
    def __init__(self, id : str, autonomy,capacity, load, max_fuel, fuel, velocity, food, node):
        super().__init__(id, autonomy, capacity, load, max_fuel, fuel, velocity, food, node)
        
