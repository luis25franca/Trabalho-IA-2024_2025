from vehicle import Vehicle

class Helicopter(Vehicle):
    def __init__(self, id : str, capacity, load, max_fuel, fuel, velocity, food, node, goal_node):
        super().__init__(self, id, capacity, load, max_fuel, fuel, velocity, food, node, goal_node)
