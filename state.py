from networkx.classes import neighbors

from map import Map
from fleet import Fleet
import math
from queue import Queue
from criticalZone import CriticalZone
from refillingStation import RefillingStation
from truck import Truck
from vehicle import Vehicle
from algorithms import Algorithms
from graph import Graph
import heapq

class State:
    def __init__(self):
        self.map = Map()
        self.fleet = Fleet()
        self.time = 0
        self.algorithm = "Greedy"
        self.algorithms = Algorithms()
        self.graph = Graph()


    def create_state(self):
        self.map.create_map()
        self.fleet.createFleet("H")
        self.initialize_graph()

    def update_state(self):
        self.time += 1
        blocked_nodes = self.map.decrement_critical_window()  # Decrement all critical zones by 1

        for vehicle in self.fleet.getActiveFleet():
            if vehicle.fuel < vehicle.autonomy:
                vehicle.fuel = 0
                vehicle.active = False
                continue
            if vehicle.supplies > 0:
                vehicle.supplies -= 1
            if vehicle.in_transit <= 0:  # Vehicle arrives at a node and needs to make a decision
                self.arrive_at(vehicle, blocked_nodes)
            else:
                vehicle.in_transit -= 1
                vehicle.fuel -= vehicle.autonomy
        if blocked_nodes:
            self.graph.remove_edges(blocked_nodes)

    def make_decision(self, vehicle, current_node, goal_node):
        flag = vehicle.flag
        choice = None
        if self.algorithm == "Lower_Cost":
            choice = self.algorithms.lower_cost(self.map, vehicle)
        elif self.algorithm == "Greedy_low":
            choice = self.algorithms.greedy_low_cost(self.map, vehicle, current_node, goal_node)
        elif self.algorithm == "Greedy":
            choice = self.algorithms.greedy(self.map, vehicle, current_node, goal_node)
        elif self.algorithm == "DFS":
            if flag:
                chosen_path = []
                self.algorithms.dfs(self.map, vehicle, chosen_path)
                vehicle.flag = False
            if vehicle.path:
                choice = vehicle.path.pop(0)
        elif self.algorithm == "BFS":
            if flag:
                chosen_path = []
                self.algorithms.bfs(self.map, vehicle, chosen_path)
                vehicle.flag = False
            if vehicle.path:
                choice = vehicle.path.pop(0)
        elif self.algorithm == "A*":
            if flag:
                self.algorithms.a_star(self.map, vehicle, current_node, goal_node)
                vehicle.flag = False
            if vehicle.path:
                choice = vehicle.path.pop(0)
        elif self.algorithm == "Uniform_Cost":
            if flag:
                self.algorithms.unicost(self.map, vehicle, current_node, goal_node)
                vehicle.flag = False
            if vehicle.path:
                choice = vehicle.path.pop(0)
        elif self.algorithm == "Dijkstra":
            if flag:
                self.algorithms.dijkstra(self.map, vehicle, current_node, goal_node)
                vehicle.flag = False
            if vehicle.path:
                choice = vehicle.path.pop(0)

        if choice is None:
            return None  # Explicitly return None when no choice can be made

        return choice

    def new_goal(self, vehicle, current_node):
       if not self.map.priorityZones:
           vehicle.active = False
           return
       lowest_critical_window = float('inf')
       goal_node = None
       refill_node = None
       nodes = self.map.nodes

       for zone in self.map.refillZones: # calculo para encontrar estimativa de refill zone mais perto
           if refill_node is None:
               refill_node = zone
           else:
               if self.estimated_distance(nodes[current_node].coordinates,zone.coordinates) < self.estimated_distance(nodes[current_node].coordinates, zone.coordinates):
                   refill_node = zone

       re_dist = self.estimated_distance(self.map.priorityZones[0].coordinates, refill_node.coordinates)
       if ((re_dist + self.estimated_distance( nodes[current_node].coordinates, self.map.priorityZones[0].coordinates)) * 2 > vehicle.fuel_distance()) or vehicle.supplies < 10: # verificação se gasolina é suficiente para chegar ao proximo goal e ir para refill zone a seguir
           vehicle.goal_node = refill_node.id
       else:
           goal_node = self.map.priorityZones[0]
           vehicle.goal_node = goal_node.id
           del self.map.priorityZones[0]

    def estimated_distance(self, current_position, next_position):
       current_x, current_y = current_position
       next_x, next_y = next_position
       return math.sqrt((next_x - current_x) ** 2 + (next_y - current_y) ** 2)

    def arrive_at(self, vehicle, blocked_nodes):
        vehicle.arrive()
        if isinstance(self.map.get_node(vehicle.node), RefillingStation):
            vehicle.refill()
        if vehicle.node == vehicle.goal_node or self.map.nodes[vehicle.goal_node].is_blocked():  # Vehicle reaches its goal or goal is blocked
            self.goal(vehicle, blocked_nodes)
        result = self.make_decision(vehicle, vehicle.node, vehicle.goal_node)
        if not result:
            vehicle.active = False
            print(f"Vehicle {vehicle.id} is stuck")
        else:
            (route, next_node) = result
            vehicle.travel_to(next_node, vehicle.travel_time(route))

    def goal(self, vehicle, blocked_nodes):
        vehicle.stack.clear()
        goal = self.map.get_node(vehicle.node)
        if isinstance(goal, CriticalZone):
            vehicle.supplies -= 5
            if not goal.save():
                self.map.unblock_node(vehicle.node)
                if vehicle.node in blocked_nodes:
                    blocked_nodes.remove(vehicle.node)
        self.new_goal(vehicle, vehicle.node)
        vehicle.stack.append(vehicle.node)
        vehicle.flag = True

    def get_vehicle_states(self):
        #self.fleet.drawFleet()
        return str(self.fleet)

    def choose_algorithm(self,option : int):
        if option == 1:
            self.algorithm = "Lower_Cost"
        elif option == 2:
            self.algorithm = "Greedy"
        elif option == 3:
            self.algorithm = "Greedy_low"
        elif option == 4:
            self.algorithm = "DFS"
        elif option == 5:
            self.algorithm = "BFS"
        elif option == 6:
            self.algorithm = "Uniform_Cost"
        elif option == 7:
            self.algorithm = "A*"
        elif option == 8:
            self.algorithm = "Dijkstra"
        self.fleet.raiseFlag()
        return True

    def change_weather(self, node, weather):
        self.fleet.raiseFlag()
        return self.map.change_weather(node, weather)

    def change_route_weather(self,node1,node2,weather):
        self.fleet.raiseFlag()
        return self.map.change_route_weather(node1,node2,weather)

    def print_graph(self):
        print("3")
        return str(self.map)

    def draw_graph(self):
            self.graph.draw()

    def initialize_graph(self):
        for node1_id, routes in self.map.routes.items():
            for route, node2_id in routes:
                node1 = self.map.get_node(node1_id)
                node2 = self.map.get_node(node2_id)
                if hasattr(node1, 'locale') and hasattr(node2, 'locale'):
                    self.graph.add_edge(node1_id, node1.locale, node2_id, node2.locale, route.distance)
                else:
                    print(f"One of the nodes ({node1_id}, {node2_id}) lacks a 'locale' attribute.")