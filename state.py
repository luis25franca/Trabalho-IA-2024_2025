import map
from map import Map
from fleet import Fleet
import math
from queue import Queue
from criticalZone import CriticalZone
from refillingStation import RefillingStation
from truck import Truck
from vehicle import Vehicle


class State():
    def __init__(self):
        self.map = Map()
        self.fleet = Fleet()
        self.time = 0
        self.algorithm = "Greedy"


    def create_state(self):
        self.map.create_map()
        self.fleet.createFleet("H")

    def update_state(self):
        self.time += 1
        for key,vehicle in self.fleet.fleet.items():
            vehicle.supplies -= 1
            if(vehicle.active == True):
                if(vehicle.in_transit <= 0):
                    if( vehicle.node == vehicle.goal_node):
                        vehicle.stack.clear()
                        self.new_goal(vehicle, vehicle.node)
                    result = self.make_decision(vehicle, vehicle.node, vehicle.goal_node)
                    if not result:
                        #vehicle.stack.clear()
                        vehicle.active = False
                        print(f"Vehicle {vehicle.id} is stuck")   # Adicionar um check mais robusto, ou arranjar maneira de sair da situação ou adicinar uma flag ao vehicle se ta ativo ou não
                    else:
                        (route, next_node) = result
                        #(route, next_node) = self.make_decision(vehicle, vehicle.node, vehicle.goal_node)
                        vehicle.travel_to(next_node, vehicle.travel_time(route))
                else:
                    if isinstance(vehicle.node, RefillingStation):
                        vehicle.refill()
                    else:
                        vehicle.supplies -= 5
                    vehicle.in_transit -= 1
                    vehicle.fuel -= vehicle.autonomy
                    if vehicle.in_transit <= 0:
                        vehicle.arrive()


    def make_decision(self, vehicle, current_node, goal_node):
        real = 0
        if self.algorithm == "Lower cost":
            real=1
            choice = self.dfs(vehicle, current_node, goal_node)
        elif self.algorithm == "Greedy":
            real=1
            choice = self.greedy_low_cost(vehicle, current_node, goal_node)
        elif self.algorithm == "DFS":
            chosen_path = self.dfs(vehicle)
        elif self.algorithm == "BFS":
            chosen_path = self.bfs(vehicle, current_node, goal_node)
        elif self.algorithm == "A*":
            chosen_path = self.aStar(vehicle, current_node, goal_node)
        elif self.algorithm== "Uniform Cost":
            chosen_path = self.custoUni(vehicle, current_node, goal_node)
        #elif self.algorithm == "Djikstra":
        if real==1:
            return choice
        return chosen_path

    def greedy_low_cost(self, vehicle, current_node_id, goal_node_id):

        neighbours = self.map.get_neighbours(current_node_id)
        best_heuristic = 1000000
        choice = None
        goal_node = self.map.get_node(goal_node_id)

        for route, next_node_id in neighbours:
            if not vehicle.already_visited(next_node_id) and vehicle.can_pass:
                next_node = self.map.get_node(next_node_id)
                print(f"the travel time is {vehicle.travel_time(route)}")
                heuristic = vehicle.travel_time(route) + (self.estimated_distance( goal_node.coordinates, next_node.coordinates) / vehicle.velocity)
                if best_heuristic > heuristic:
                    best_heuristic = heuristic
                    choice = (route, next_node_id)
        if not choice: return self.unstuck(vehicle, neighbours)
        else: return choice

    def unstuck(self, vehicle, neighbours):
        for i in range(len(vehicle.stack)):
            for neighbour in neighbours:
                if vehicle.stack[i] in neighbour:
                    del vehicle.stack[i]
                    return neighbour
        return None


    """ 
    def get_arc_cost(self, node1, node2):
        custoT = math.inf
        a = self.map[node1]
        for (nodo, custo) in a:
            if nodo == node2:
                custoT = custo
        return custoT


    def calcula_custo(self, caminho):
       teste = caminho
       custo = 0
       i = 0
       while i + 1 < len(teste):
           custo = custo + self.get_arc_cost(teste[i], teste[i + 1])
           i = i + 1
       return custo
    
       self.node = node
       self.goal_node = node
       self.next_node = None
       self.stack = []
       self.stack.append(node)
    """

    def lower_cost(self,vehicle):
        current_node = vehicle.get_node()
        goal_node = vehicle.get_goal_node()

        if current_node == goal_node:
            vehicle.stack.clear()
            return None
        neighbours = self.map.get_neighbours(current_node)

        best_choice = 1000000
        for route, next_node_id in neighbours:
            if not vehicle.already_visited(next_node_id):
                if vehicle.can_pass(route):
                    tt = vehicle.travel_time(route)
                    if best_choice > tt:
                        best_choice = tt
                        choice = (route, next_node_id)
        if not choice: return self.unstuck(vehicle, neighbours)
        else: return choice

    def dfs(self,vehicle : Vehicle, chosen_path=[]):
       current_node = vehicle.get_node()
       goal_node = vehicle.get_goal_node()
       vehicle.stack.add(current_node)
       if current_node == goal_node:
           #custoT = self.calcula_custo(path)
           vehicle.stack.clear()
           return chosen_path

       #neighbours -> (route,next_node_id)
       neighbours = self.map.get_neighbours(current_node)

       #iterar so por neighbors se a ordem n interessa
       sorted_neighbours = sorted(
           neighbours,
           key=lambda neighbour: neighbour[0].get_distance()
       )

       for neighbour in sorted_neighbours:
           if neighbour not in vehicle.stack:
               vehicle.current_node = neighbour
               chosen_path.append(neighbour)
               result = self.dfs(vehicle,chosen_path) #neighbor
               if result is not None:
                   return result
       chosen_path.pop()
       return None

    def bfs(self,vehicle : Vehicle):
        current_node = vehicle.get_node()
        goal_node = vehicle.get_goal_node()
        stack = vehicle.stack

        q = Queue()

        q.put(current_node)
        stack.add(current_node)

        parent = dict()
        parent[current_node] = None

        path_found = False
        while not q.empty() and path_found == False:
            nodo_atual = q.get()
            if nodo_atual == goal_node:
                path_found = True
            else:
                for (adjacente, peso) in self.m_graph[nodo_atual]:
                    if adjacente not in stack:
                        q.put(adjacente)
                        parent[adjacente] = nodo_atual
                        stack.add(adjacente)

        vehicle.stack = stack
        path = []

        if path_found:
            path.append(goal_node)
            while parent[goal_node] is not None:
                path.append(parent[goal_node])
                goal_node = parent[goal_node]
            path.reverse()
        return


    def aStar(self,vehicle, current_node, goal_node):
       return True

    def custoUni(self,vehicle, current_node, goal_node):
       return True


    def new_goal(self, vehicle, current_node):
       if not self.map.priorityZones:
           vehicle.active = False
           return
       lowest_critical_window = float('inf')
       goal_node = None
       refill_node = None
       nodes = self.map.nodes

       for zone in self.map.refillZones: # calculo para encontrar estimativa de refill zone mais perto
           if refill_node == None:
               refill_node = zone
           else:
               if self.estimated_distance(nodes[current_node].coordinates,zone.coordinates) < self.estimated_distance(nodes[current_node].coordinates, zone.coordinates):
                   refill_node = zone

       re_dist = self.estimated_distance(nodes[current_node].coordinates, refill_node.coordinates)
       print(f" re dist = {re_dist}, gasoldist{vehicle.gasol_distance()}, soma = {(re_dist + self.estimated_distance( nodes[current_node].coordinates, self.map.priorityZones[0].coordinates)) * 1.5} ")
       if ((re_dist + self.estimated_distance( nodes[current_node].coordinates, self.map.priorityZones[0].coordinates)) * 1.5 > vehicle.gasol_distance()) or vehicle.supplies < 10: # verificação se gasolina é suficiente para chegar ao proximo goal e ir para refill zone a seguir
           vehicle.goal_node = refill_node.id
       else:
           goal_node = self.map.priorityZones[0]
           vehicle.goal_node = goal_node.id
           del self.map.priorityZones[0]




    def estimated_distance(self, current_position, next_position):
       current_x, current_y = current_position
       next_x, next_y = next_position
       return math.sqrt((next_x - current_x) ** 2 + (next_y - current_y) ** 2)


    def get_vehicle_states(self):
       self.fleet.drawFleet()






