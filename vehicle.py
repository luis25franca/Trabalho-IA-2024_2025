class Vehicle:

    def __init__(self, id: str, autonomy: float, capacity: float, load: float, max_fuel: float, fuel: float, velocity: float, food: float, node: str, goal_node: str):
        self.id = id
        self.autonomy = autonomy
        self.capacity = capacity
        self.load = load
        self.max_fuel = max_fuel
        self.fuel = fuel
        self.velocity = velocity
        self.food = food 
        self.node = node
        self.goal_node = None
        self.in_transit = 0     #Tempo que demora a percorrer uma certa rota, quando esta a 0 tem que determinar um novo next_node
        self.next_node = None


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

    def set_load(self, load: float):
        self.load = load

    def get_load(self) -> float:
        return self.load

    def set_capacity(self, capacity: float):
        self.capacity = capacity

    def get_capacity(self) -> float:
        return self.capacity

    def set_velocity(self, velocity: float):
        self.velocity = velocity

    def get_velocity(self) -> float:
        return self.velocity

    def set_food(self, food: float):
        self.food = food

    def get_food(self) -> float:
        return self.food

    def set_node(self, node: str):
        self.node = node

    def get_node(self) -> str:
        return self.node

    def set_goal_node(self, goal_node: str):
        self.goal_node = goal_node

    def get_goal_node(self) -> str:
        return self.goal_node


#n sei se isto vai ser verificado aqui
    def refill(self):
        self.fuel = self.max_fuel

    def is_at_goal(self) -> bool:
        return self.node == self.goal_node
    
    def travel_to(self, next_node,  travel_time):
        self.next_node = next_node
        self.in_transit = travel_time


    
