from vehicle import Vehicle

class Truck(Vehicle):
    def __init__(self, id : str, autonomy,capacity,  max_fuel, fuel, velocity, supplies, node):
        super().__init__(id, autonomy, capacity, max_fuel, fuel, velocity, supplies, node)
        
    def can_pass(self, route):
        if route.terrain == 0 or route.climate == 3:
            return False
        else: return True

    def travel_time(self, route):
        multiplier = 1
        if route.terrain == 2:
            multiplier = multiplier*2
        if route.climate == 1 or route.climate == 2:
           multiplier = multiplier *2
        return route.distance/self.velocity * multiplier