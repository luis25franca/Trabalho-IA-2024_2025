import map
from map import Map
from fleet import Fleet
import math
from queue import Queue
from criticalZone import CriticalZone
from refillingStation import RefillingStation
from truck import Truck
from vehicle import Vehicle


class State:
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
        for vehicle in self.fleet.getActiveFleet():
            vehicle.supplies -= 1
            if vehicle.in_transit <= 0: # O veículo chega a um nodo e precisa de fazer uma decisão de onde ir a seguir
                vehicle.arrive()
                if isinstance(self.map.get_node(vehicle.node), RefillingStation):
                    vehicle.refill()
                if vehicle.node == vehicle.goal_node: #Caso em que o veiculo chega ao seu objetivo
                    vehicle.stack.clear()
                    if isinstance(self.map.get_node(vehicle.node), CriticalZone):
                        vehicle.supplies -= 5
                    self.new_goal(vehicle, vehicle.node)
                    vehicle.flag = True
                result = self.make_decision(vehicle, vehicle.node, vehicle.goal_node)
                if not result:
                    vehicle.active = False
                    print(f"Vehicle {vehicle.id} is stuck")
                else:
                    (route, next_node) = result
                    vehicle.travel_to(next_node, vehicle.travel_time(route))
            else:
                vehicle.in_transit -= 1
                vehicle.fuel -= vehicle.autonomy


    def make_decision(self, vehicle, current_node, goal_node):
        flag = vehicle.flag
        choice = None
        if self.algorithm == "Lower_Cost":
            choice = self.lower_cost(vehicle)
        elif self.algorithm == "Greedy_low":
            choice = self.greedy_low_cost(vehicle, current_node, goal_node)
        elif self.algorithm == "Greedy":
            choice = self.greedy(vehicle,current_node,goal_node)
        elif self.algorithm == "DFS":
            if flag:
                self.dfs(vehicle, current_node, goal_node)
                vehicle.flag = False
            choice = vehicle.path.pop()
        elif self.algorithm == "BFS":
            if flag:
                self.bfs(vehicle, current_node, goal_node)
                vehicle.flag = False
            choice = vehicle.path.pop()
        elif self.algorithm == "A*":
            if flag:
                self.aStar(vehicle, current_node, goal_node)
                vehicle.flag = False
            choice = vehicle.path.pop()
        elif self.algorithm== "Uniform Cost":
            if flag:
                self.unicost(vehicle, current_node, goal_node)
                vehicle.flag = False
            choice = vehicle.path.pop()
        #elif self.algorithm == "Dijkstra":
        return choice


    def greedy(self, vehicle, current_node_id, goal_node_id):
        neighbours = self.map.get_neighbours(current_node_id)
        best_heuristic = 1000000
        choice = None
        goal_node = self.map.get_node(goal_node_id)

        for route, next_node_id in neighbours:
            if not vehicle.already_visited(next_node_id) and vehicle.can_pass:
                next_node = self.map.get_node(next_node_id)
                print(f"the travel time is {vehicle.travel_time(route)}")
                heuristic = (self.estimated_distance( goal_node.coordinates, next_node.coordinates) / vehicle.velocity)
                if best_heuristic > heuristic:
                    best_heuristic = heuristic
                    choice = (route, next_node_id)
        if not choice: return self.unstuck(vehicle, neighbours)
        else: return choice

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
                   vehicle.flag = False
                   vehicle.path = chosen_path
                   return result
            chosen_path.pop()
            vehicle.flag = False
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
            node = q.get()
            if node == goal_node:
                path_found = True
            else:
                for neighbour in self.map.get_neighbours(node):
                    if neighbour not in stack:
                        q.put(neighbour)
                        parent[neighbour] = node
                        stack.add(neighbour)

        vehicle.stack = stack
        path = []

        if path_found:
            path.append(goal_node)
            while parent[goal_node] is not None:
                path.append(parent[goal_node])
                goal_node = parent[goal_node]
            path.reverse()
        vehicle.path = path
        return path


    def aStar(self,vehicle, current_node, goal_node):
        return True

    def unicost(self,vehicle, current_node, goal_node):
        # open_list é uma lista de nós que foram visitados, mas cujos vizinhos não foram inspeccionados, começa com o nó inicial
        # closed_list é uma lista de nós que foram visitados e cujos os vizinhos foram inspeccionados
        vehicle.stack = {current_node}
        closed_list = set([])

        # g contém as distâncias atuais de start_node para todos os outros nós
        distancias = {}

        distancias[current_node] = 0

        # parents contém um mapa de adjacência de todos os nós
        parents = {}
        parents[current_node] = current_node

        while len(vehicle.stack) > 0:
            n = None

            # encontrar um nó com o valor mais baixo de f() - função de avaliação
            for node in vehicle.stack:
                if n == None or distancias[node]< distancias[n]:
                    n = node
            if n == None:
                print('Path does not exist!')

            # se o nó atual for o stop_node, então começamos a reconstruir o caminho do mesmo até ao start_node
            if n == goal_node:

                while parents[n] != n:
                    vehicle.path.append(n)
                    n = parents[n]

                vehicle.path.append(current_node)
                vehicle.path.reverse()

            # para todos os vizinhos do nó atual
            for node in self.map.getNeighbours(n):
                # se o nó atual não estiver em open_list e closed_list, adicione-se a open_list
                route = self.map.get_route(node, n)
                if node not in vehicle.stack and closed_list:
                    vehicle.stack.add(node)
                    parents[node] = n
                    distancias[node] = distancias[n] + route.distance

                else:
                    if distancias[node] > distancias[n] + route.distance:
                        distancias[node] = distancias[n] + route.distance
                        parents[node] = n

                        if node in closed_list:
                            closed_list.remove(node)
                            vehicle.stack.add(node)

            # remova n da open_list e adicione-o close_list porque todos os seus vizinhos foram inspecionados
            vehicle.stack.remove(n)
            closed_list.add(n)
        print('Path does not exist!')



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

       re_dist = self.estimated_distance(self.map.priorityZones[0].coordinates, refill_node.coordinates)
       if ((re_dist + self.estimated_distance( nodes[current_node].coordinates, self.map.priorityZones[0].coordinates)) * 1.5 > vehicle.fuel_distance()) or vehicle.supplies < 10: # verificação se gasolina é suficiente para chegar ao proximo goal e ir para refill zone a seguir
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



