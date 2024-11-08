import node
from helicopter import Helicopter
from truck import Truck

class Fleet:
    def __init__(self):
        self.fleet = {}

    def createFleet(self, initial_node):
        truck1 = Truck( "0", 50, 5, 50, 50, 10, 30, initial_node)
        truck2 = Truck( "1", 50, 5, 50, 50, 10, 30, initial_node)
        heli1 = Helicopter( "2", 50, 5, 50, 50, 10, 30, initial_node)
        heli2 = Helicopter( "3", 50, 5, 50, 50, 10, 30, initial_node)
        self.fleet[truck1.id] = truck1
        self.fleet[truck2.id] = truck2
        self.fleet[heli1.id] = heli1
        self.fleet[heli2.id] = heli2
