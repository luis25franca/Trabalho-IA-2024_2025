from vehicle import Vehicle

class Helicopter(Vehicle):
    def __init__(self, id : str, autonomy, capacity, max_fuel, fuel, velocity, supplies, node):
        super().__init__(id, autonomy, capacity, max_fuel, fuel, velocity, supplies, node)

    def can_pass(self, route):
        if route.climate == 2 or route.climate == 3:
            return False
        else: return True

    def travel_time(self, route):
        multiplier = 1
        if route.climate == 1:
           multiplier = multiplier *2
        return route.distance/self.velocity * multiplier

    def __str__(self):
        if(self.active == False):
            return (f"Helicopter: {self.id} is inactive")
        elif(self.node == self.goal_node):
            return (f"Helicopter: {self.id} arrived at goal node {self.goal_node} Autonomy: {self.autonomy}, Goal_node: {self.goal_node}  Fuel: {self.fuel}, Velocity: {self.velocity}, Supplies: {self.supplies}")
        elif(self.in_transit <= 0):
            return (f"Helicopter: {self.id} is at {self.next_node}; Goal_node: {self.goal_node} Autonomy: {self.autonomy}, Goal_node: {self.goal_node}  Fuel: {self.fuel}, Velocity: {self.velocity}, Supplies: {self.supplies}")
        elif (self.in_transit > 0):
            return (f"Helicopter: {self.id} is in transit from {self.node} to {self.next_node} remaining ticks : {self.in_transit}; Goal_node: {self.goal_node} Autonomy: {self.autonomy},  Fuel: {self.fuel}, Velocity: {self.velocity}, Supplies: {self.supplies}")
