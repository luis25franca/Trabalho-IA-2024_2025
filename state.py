from map import Map
from fleet import Fleet
import math
from criticalZone import CriticalZone
from truck import Truck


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
            if(vehicle.active == True):
                if(vehicle.in_transit <= 0):
                    if( vehicle.node == vehicle.goal_node): 
                        vehicle.stack.clear()
                        self.new_goal(vehicle, vehicle.node)
                    result = self.make_decision(vehicle, vehicle.node, vehicle.goal_node)
                    if result == None:
                        vehicle.stack.clear()
                        vehicle.active = False
                        print(f"Vehicle {vehicle.id} is stuck")   # Adicionar um check mais robusto, ou arranjar maneira de sair da situação ou adicinar uma flag ao vehicle se ta ativo ou não
                    else:
                        (route, next_node) = result
                        #(route, next_node) = self.make_decision(vehicle, vehicle.node, vehicle.goal_node)
                        vehicle.travel_to(next_node, self.travel_time(vehicle, route))
                else:
                    vehicle.in_transit -= 1
                    vehicle.fuel -= vehicle.autonomy
                    if vehicle.in_transit <= 0:
                        vehicle.arrive()


    def make_decision(self, vehicle, current_node, goal_node):
        real = 0
        if self.algorithm == "DFS":
            real=1
            choice = self.dfs(vehicle, current_node, goal_node)
        elif self.algorithm == "Greedy":
            real=1
            choice = self.greedy(vehicle, current_node, goal_node)
        elif self.algorithm == "BFS": 
            chosen_path = self.bfs(vehicle, current_node, goal_node)
        elif self.algorithm == "A*":
            chosen_path = self.aStar(vehicle, current_node, goal_node)
        elif self.algorithm== "custo_uniforme":
            chosen_path = self.custoUni(vehicle, current_node, goal_node)
        #elif self.algorithm == "Djikstra":
        if real==1:    
            return choice
        return chosen_path
    
    def greedy(self, vehicle, current_node_id, goal_node_id):
        #heuristica = tempo espectado do proximo nodo até ao objetivo + tempo espectado de demora ate ao proximo nodo
        
        neighbours = self.map.get_neighbours(current_node_id)
        heuristic = 0
        best_heuristic = 1000000
        #current_node = self.map.get_node(current_node_id)
        goal_node = self.map.get_node(goal_node_id)
        for route, next_node_id in neighbours:
            if not vehicle.already_visited(next_node_id):
                if self.travel_time(vehicle, route) >= 0:
                    next_node = self.map.get_node(next_node_id)
                    heuristic = self.travel_time(vehicle,route) + (self.estimated_distance( goal_node.coordinates, next_node.coordinates) / vehicle.velocity)
                    if best_heuristic > heuristic:
                        best_heuristic = heuristic
                        choice = (route, next_node_id)
            else: choice = None
        return choice
    

    def calcula_custo(self, caminho):
        teste = caminho
        custo = 0
        i = 0
        while i + 1 < len(teste):
            custo = custo + self.get_arc_cost(teste[i], teste[i + 1])
            i = i + 1
        return custo

    def dfs(self,vehicle, current_node, goal_node, path=[], visited=set()):
        path.append(current_node)
        visited.add(current_node)

        if current_node == goal_node:
            custoT = self.calcula_custo(path)
            return (path, custoT)
        
        neighbors = self.map.get_neighbors(current_node)
        sorted_neighbors = sorted(
            neighbors, 
            key=lambda neighbor: self.map.get_route(current_node, neighbor).get_distance()
        )

        for neighbor in sorted_neighbors:
            if neighbor not in visited:
                result = self.dfs(vehicle, neighbor, goal_node, path, visited)
                if result is not None:
                    return result
        path.pop()
        return None
    
    def bfs(self,vehicle, current_node, goal_node):
        return True
    
    def aStar(self,vehicle, current_node, goal_node):
        return True
    
    def custoUni(self,vehicle, current_node, goal_node):
        return True

    
    def new_goal(self, vehicle, current_node):
        lowest_critical_window = float('inf')  
        goal_node = None
        refill_node = None
        nodes = self.map.nodes
        # Fazer aqui alguma verificação se vai para um refill u um novo nodo
        goal_node = self.map.priorityZones[0]
        vehicle.goal_node = goal_node.id
        del self.map.priorityZones[0]
        '''for node in self.map.priorityZones:
        #for int i in range(0,3): #Esta solução seria boa para ver os primeiros 4 elementso de uma lista e atribuir o mais perto ao veiculo
                
            else :
                if refill_node == None:
                    refill_node = node_id
                else:
                    if self.estimated_distance( nodes[current_node].coordinates, nodes[node].coordinates) < self.estimated_distance( nodes[current_node].coordinates, nodes[refill_node].coordinates):
                        refill_node = node_id                
        '''
        #re_dist = self.estimated_distance( nodes[current_node].coordinates, nodes[refill_node].coordinates)
        #if re_dist + self.estimated_distance( nodes[current_node].coordinates, nodes[goal_node].coordinates) < vehicle.gasol_distance():
        #    vehicle.goal_node = refill_node
        #else:
        #vehicle.goal_node = goal_node.id

    




    def estimated_distance(self, current_position, next_position):
        current_x, current_y = current_position
        next_x, next_y = next_position
        return math.sqrt((next_x - current_x) ** 2 + (next_y - current_y) ** 2)

    def travel_time(self, vehicle, route) :   #Melhorar os calculos disto depois
        #if(isInstance(vehicle, Helicopter)) :
        if route.terrain == 0:
            if isinstance(vehicle, Truck):
                return -1
            else: 
                return self.check_climate(route.distance, vehicle, route.terrain)
            
        elif route.terrain == 1:
            return self.check_climate(route.distance, vehicle, route.terrain)

        elif route.terrain == 2:
            if isinstance(vehicle, Truck):
                return self.check_climate(route.distance, vehicle, route.terrain) * 2
            else: 
                return self.check_climate(route.distance, vehicle, route.terrain)
            

    def check_climate(self, distance, vehicle, terrain):
        if terrain == 0: 
            return distance/vehicle.velocity
            
        elif terrain == 1:
            return distance/vehicle.velocity * 2

        elif terrain == 2:
            if isinstance(vehicle, Truck):
                return (distance/vehicle.velocity) * 2
            else: 
                return -1
        else:
            return -1
 
        
    def get_vehicle_states(self):
        self.fleet.drawFleet()

    def change_the_weather(self, node1_id,node2_id, new_weather):
        flag = self.map.change_weather(node1_id,node2_id, new_weather)

    
        


