from map import Map
from fleet import Fleet
import math
from criticalZone import CriticalZone

class State():
    def __init__(self):
        self.map = Map()
        self.fleet = Fleet()
        self.time = 0
        self.algorithm = "DFS"

        
    def create_state(self):
        self.map.create_map()
        self.fleet.createFleet()

    def update_state(self):
        time += 1
        for vehicle in self.fleet.fleet:
            if(vehicle.inTransit == 0):
                if( vehicle.node == vehicle.goal_node): 
                    self.new_goal(vehicle, vehicle.node)
                (route, next_node) = self.make_decision(vehicle, vehicle.node, vehicle.goal_node)
                vehicle.travel_to(next_node, self.travel_time(vehicle, vehicle.node, next_node, route))
            else:
                vehicle.inTransit -= 1

    def make_decision(self, vehicle, current_node, goal_node):
        if self.algorithm == "DFS":
            choice = self.dfs(vehicle, current_node, goal_node)
        elif self.algorithm == "Greedy":
            choice = self.greedy(vehicle, current_node, goal_node)

        return choice

    def dfs(self,vehicle, current_node, goal_node):
        return True
    
    def greedy(self, vehicle, current_node, goal_node):
        #heuristica = tempo espectado do proximo nodo até ao objetivo + tempo espectado de demora ate ao proximo nodo
        
        neighbours = self.map.get_neighbours(current_node)
        heuristic = 0
        best_heuristic = 1000000
        for(route, next_node_id) in neighbours:
            next_node = self.map.nodes[next_node_id]
            heuristic = self.travel_time(vehicle, current_node, next_node, route) + self.estimated_distance( current_node.coordinates, next_node.coordinates) * vehicle.velocity
            if best_heuristic > heuristic:
                best_heuristic = heuristic
                choice = (route, next_node_id)
        return choice


            


    
    def new_goal(self, vehicle, current_node):
        lowest_critical_window = 0
        for node_id, node in self.map.nodes :
            n = CriticalZone(node)
            if(n.get_critical_window() < lowest_critical_window):
                lowest_critical_window = n.get_critical_window()
                goal_node = node_id

        return goal_node

    def estimated_distance(self, current_position, next_position):
        current_x, current_y = current_position
        next_x, next_y = next_position
        return math.sqrt((next_x - current_x) ** 2 + (next_y - current_y) ** 2)

    def travel_time(self, vehicle, current_node, next_node, route) :   #Melhorar os cálculos disto depois
        if(isInstance(vehicle, Helicopter)) :
            return vehicle.velocity * route.distance
        if(isInstance(vehicle, Truck)) :
            return vehicle.velocity * route.distance


