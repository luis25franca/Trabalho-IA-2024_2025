from vehicle import Vehicle

class Helicopter(Vehicle):
    def __init__(self, id : str, autonomy, capacity, max_fuel, fuel, velocity, supplies, node):
        super().__init__(id, autonomy, capacity, max_fuel, fuel, velocity, supplies, node)

    def can_pass(self, route):
        if route.climate == 3 or route.climate == 4:
            return False
        else: return True

    def travel_time(self, route):
        multiplier = 1
        if route.climate == 1:
           multiplier = multiplier *2
        return route.distance/self.velocity * multiplier
