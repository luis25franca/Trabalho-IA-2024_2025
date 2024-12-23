from abc import ABC, abstractmethod

class Vehicle(ABC):

    def __init__(self, id: str, autonomy: float, capacity: float, max_fuel: float, fuel: float, velocity: float, supplies: float, node: str):
        self.id = id
        self.autonomy = autonomy
        self.capacity = capacity
        self.max_fuel = max_fuel
        self.fuel = fuel
        self.velocity = velocity
        self.supplies = supplies
        self.node = node
        self.goal_node = node
        self.in_transit = 0     #Tempo que demora a percorrer uma certa rota, quando esta a 0 tem que determinar um novo next_node
        self.next_node = node
        self.path = []
        self.stack = [node]
        self.active = True
        self.flag = True



    def set_autonomy(self, autonomy: float):
        self.autonomy = autonomy

    def get_autonomy(self) -> float:
        return self.autonomy

    def set_max_fuel(self, max_fuel: float):
        self.max_fuel = max_fuel

    def get_max_fuel(self) -> float:
        return self.max_fuel

    def set_fuel(self, fuel: float):
        self.fuel = fuel

    def get_fuel(self) -> float:
        return self.fuel

    def set_capacity(self, capacity: float):
        self.capacity = capacity

    def get_capacity(self) -> float:
        return self.capacity

    def set_velocity(self, velocity: float):
        self.velocity = velocity

    def get_velocity(self) -> float:
        return self.velocity

    def set_supplies(self, supplies: float):
        self.supplies = supplies

    def get_supplies(self) -> float:
        return self.supplies

    def set_node(self, node: str):
        self.node = node

    def get_node(self) -> str:
        return self.node

    def set_goal_node(self, goal_node: str):
        self.goal_node = goal_node

    def get_goal_node(self) -> str:
        return self.goal_node

    def set_flag(self, flag):
        self.flag = flag

    def get_flag(self):
        return self.flag

    def arrive(self):
        self.node = self.next_node
        self.next_node = None
        self.stack.append(self.node)

    
    def already_visited(self, node):
        if node in self.stack:
            return True
        else:
            return False


    def refill(self):
        self.fuel = self.max_fuel
        self.supplies = self.capacity
    
    def travel_to(self, next_node,  travel_time):
        self.next_node = next_node
        self.in_transit = travel_time


    def __str__(self):
        return (f"ID: {self.id}, Autonomy: {self.autonomy}, Capacity: {self.capacity},  "
                f"Max Fuel: {self.max_fuel}, Fuel: {self.fuel}, Velocity: {self.velocity}, Supplies: {self.supplies} "
                f"Node: {self.node}, Goal Node: {self.goal_node}, In Transit: {self.in_transit}, Next Node: {self.next_node} "
                f"Active: {self.active}")


    def fuel_distance(self):
        return (self.velocity * self.fuel) / self.autonomy

    @abstractmethod
    def can_pass(self, route):
        pass

    @abstractmethod
    def travel_time(self, route):
        pass

    
