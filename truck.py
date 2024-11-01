import vehicle

class Truck(vehicle):
    def __init__(self, id : str, autonomy, capacity, load, max_fuel, fuel, velocity, food, node):
        super().__init__(self, id, autonomy, capacity, load, max_fuel, fuel, velocity, food, node)
        
