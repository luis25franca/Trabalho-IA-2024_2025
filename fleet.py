import node
from helicopter import Helicopter
from truck import Truck

class Fleet:
    def __init__(self):
        self.fleet = {}


    def createFleet(self, initial_node):
        #id, autonomy, capacity, max_fuel, fuel, velocity, supplies, node
        truck1 = Truck( "0", 1,50,  50, 50, 2, 30, initial_node)
        truck2 = Truck( "1", 1,50,  50, 50, 2, 30, initial_node)
        heli1 = Helicopter( "2", 3,50, 50, 50, 4, 30, initial_node)
        heli2 = Helicopter( "3", 3,50, 50, 50, 4, 30, initial_node)
        self.fleet[truck1.id] = truck1
        self.fleet[truck2.id] = truck2
        self.fleet[heli1.id] = heli1
        self.fleet[heli2.id] = heli2

    

    def drawFleet(self):
        for key, vehicle in self.fleet.items():
            print(vehicle)

    def getActiveFleet(self):
        result = []
        for key, vehicle in self.fleet.items():
            if vehicle.active:
                result.append(vehicle)
        return result

    def raiseFlag(self):
        for vehicle in self.fleet.values():
            vehicle.flag = True

    def __str__(self):
        out = ""
        for key, vehicle in self.fleet.items():
            out = out + str(vehicle) + "\n"
        return out
        