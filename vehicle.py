class Vehicle:

    def __init__(self, id : str, autonomy, capacity, load, max_fuel, fuel, velocity, food, node):
        self.id = id
        self.autonomy = autonomy
        self.capacity = capacity
        self.load = load
        self.max_fuel = max_fuel
        self.fuel = fuel
        self.velocity = velocity
        self.food = food 
        self.node = node


    def setautonomy(self, autonomy):
        self.autonomy = autonomy

    def getautonomy(self):
        return self.autonomy

    def getMaxFuel(self):
        return self.max_fuel

    def setMaxFuel(self, max_fuel):
        self.max_fuel = max_fuel

    
