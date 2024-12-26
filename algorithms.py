#from ftplib import print_line

from map import Map
import math
from queue import Queue, PriorityQueue
import heapq
from collections import deque

class Algorithms:
    def unstuck(self, vehicle, neighbours):
        for i in range(len(vehicle.stack)):
            for neighbour in neighbours:
                if vehicle.stack[i] in neighbour:
                    del vehicle.stack[i]
                    return neighbour
        return None

    def estimated_distance(self, current_position, next_position):
       current_x, current_y = current_position
       next_x, next_y = next_position
       return math.sqrt((next_x - current_x) ** 2 + (next_y - current_y) ** 2)

    def greedy(self, map : Map, vehicle, current_node_id, goal_node_id):
        neighbours = map.get_neighbours(current_node_id)
        best_heuristic = 1000000
        choice = None
        goal_node = map.get_node(goal_node_id)

        for route, next_node_id in neighbours:
            if not vehicle.already_visited(next_node_id) and vehicle.can_pass:
                next_node = map.get_node(next_node_id)
                print(f"the travel time is {vehicle.travel_time(route)}")
                heuristic = (self.estimated_distance( goal_node.coordinates, next_node.coordinates) / vehicle.velocity)
                if best_heuristic > heuristic:
                    best_heuristic = heuristic
                    choice = (route, next_node_id)
        if not choice: return self.unstuck(vehicle, neighbours)
        else: return choice

    def greedy_low_cost(self, map : Map, vehicle, current_node_id, goal_node_id):
        neighbours = map.get_neighbours(current_node_id)
        best_heuristic = 1000000
        choice = None
        goal_node = map.get_node(goal_node_id)

        for route, next_node_id in neighbours:
            if not vehicle.already_visited(next_node_id) and vehicle.can_pass:
                next_node = map.get_node(next_node_id)
                print(f"the travel time is {vehicle.travel_time(route)}")
                heuristic = vehicle.travel_time(route) + (self.estimated_distance( goal_node.coordinates, next_node.coordinates) / vehicle.velocity)
                if best_heuristic > heuristic:
                    best_heuristic = heuristic
                    choice = (route, next_node_id)
        if not choice: return self.unstuck(vehicle, neighbours)
        else: return choice

    def lower_cost(self, map: Map, vehicle):
        current_node = vehicle.get_node()
        goal_node = vehicle.get_goal_node()
        choice = None
        if current_node == goal_node:
            vehicle.stack.clear()
            return None
        neighbours = map.get_neighbours(current_node)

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
    """
    def dfs(self, map : Map, vehicle, chosen_path):
       current_node = vehicle.get_node()
       goal_node = vehicle.get_goal_node()

       vehicle.stack.append(current_node)

       if current_node == goal_node:
           vehicle.stack.clear()
           return chosen_path

       neighbours = map.get_neighbours(current_node)
       for neighbour in neighbours:
            if neighbour not in vehicle.stack:
               #vehicle.travel_to(neighbour[1],vehicle.travel_time(neighbour[0]))
               vehicle.current_node = neighbour[1]
               print(vehicle.current_node)

               chosen_path.append(neighbour[1])

               result = self.dfs(map,vehicle,chosen_path)
               print("HELLO")
               if result is not None:
                   vehicle.flag = False
                   vehicle.path = chosen_path
                   #return result
            #chosen_path.pop()
            vehicle.flag = False
            return None
    """
    def dfs(self, map: Map, vehicle, chosen_path):
        current_node = vehicle.get_node()
        goal_node = vehicle.get_goal_node()

        stack = [(current_node, [])]  # Stack holds (node, path)

        while stack:
            node, path = stack.pop()
            if node == goal_node:
                vehicle.path = chosen_path
                return path

            if node not in vehicle.stack:  # Ensure no cycles
                vehicle.stack.append(node)


                neighbours = map.get_neighbours(node)
                for neighbour in neighbours:
                    if neighbour[1] not in vehicle.stack:
                        chosen_path.append(neighbour)
                        stack.append((neighbour[1], path + [neighbour[1]]))
                        break

        return None  # No path found


    def bfs(self, map: Map, vehicle, chosen_path):
        current_node = vehicle.get_node()
        goal_node = vehicle.get_goal_node()

        queue = deque([(current_node, [])])  # Queue holds (node, path)
        visited = {current_node}  # Track visited nodes

        while queue:
            node, path = queue.popleft()  # Pop from the front of the queue (FIFO)

            if node == goal_node:
                vehicle.path = chosen_path
                return path

            # Get neighbors of the current node
            neighbours = map.get_neighbours(node)
            for neighbour in neighbours:
                if neighbour[1] not in visited:  # Avoid revisiting nodes
                    visited.add(neighbour[1])  # Mark the neighbour as visited
                    new_path = path + [neighbour[1]]
                    chosen_path.append(neighbour)  # Add to chosen path
                    queue.append((neighbour[1], new_path))  # Enqueue the neighbor with its path

        return None

    def unicost(self, map: Map, vehicle, current_node, goal_node):
        # open_list é uma lista de tuplas (route, node) que foram visitados, mas cujos vizinhos não foram inspecionados
        open_list = [(None, current_node)]
        closed_list = set()

        # distance contém as distâncias atuais de start_node para todos os outros nós
        distance = {current_node: 0}

        # parents contém um mapa de adjacência de todos os nós
        parents = {current_node: current_node}

        while len(open_list) > 0:
            n = None
            route_to_n = None

            # Encontrar um nó com o valor mais baixo de f() - função de avaliação (usando a distância)
            for route, node in open_list:
                if n is None or distance[node] + self.get_heuristic(map, node, vehicle.goal_node) < distance[
                    n] + self.get_heuristic(map, n, vehicle.goal_node):
                    n = node
                    route_to_n = route

            if n is None:
                print('Path does not exist!')
                return

            # Se o nó atual for o goal_node, começamos a reconstruir o caminho do mesmo até ao start_node
            if n == goal_node:
                while parents[n] != n:
                    vehicle.path.append((route_to_n, n))  # Adiciona rota e nó ao caminho
                    n = parents[n]
                return

            # Para todos os vizinhos do nó atual
            for (route, node) in map.get_neighbours(n):
                # Se o nó não estiver em open_list nem em closed_list, adiciona-o
                if node not in [n for _, n in open_list] and node not in closed_list:
                    open_list.append((route, node))
                    parents[node] = n
                    distance[node] = distance[n] + route.distance
                else:
                    if distance[node] > distance[n] + route.distance:
                        distance[node] = distance[n] + route.distance
                        parents[node] = n

                        if node in closed_list:
                            closed_list.remove(node)
                            open_list.append((route, node))

            # Remove n de open_list e adiciona-o a closed_list porque todos os seus vizinhos foram inspecionados
            open_list = [(route, node) for route, node in open_list if node != n]
            closed_list.add(n)

        print('Path does not exist!')

    def get_heuristic(self, map: Map, node1, node2):
        return self.estimated_distance(map.nodes[node1].coordinates,map.nodes[node2].coordinates)

    def dijkstra(self, map: Map, vehicle, current_node, goal_node):
        # Min-heap priority queue for Dijkstra's algorithm, stores (distance, node)
        open_list = []
        heapq.heappush(open_list, (0, current_node))  # Priority queue stores (distance, node_id)

        came_from = {}  # Keeps track of the best parent node
        distance = {current_node: 0}  # Distance from start to each node

        while open_list:
            # Get the node with the smallest distance (min-heap)
            current_distance, current = heapq.heappop(open_list)

            # If the goal node is reached, reconstruct the path
            if current == goal_node:
                path = []
                while current in came_from:
                    prev = came_from[current]
                    route = next((r for r, n in map.get_neighbours(prev) if n == current), None)
                    path.append((route, current))
                    current = prev
                vehicle.path = path[::-1]  # Reverse path for correct order
                return vehicle.path

            # Explore neighbors
            for route, neighbor in map.get_neighbours(current):
                if not vehicle.can_pass(route):  # Skip if vehicle cannot pass through this route
                    continue

                # Calculate tentative distance
                tentative_distance = current_distance + route.distance

                # If a shorter path to the neighbor is found
                if neighbor not in distance or tentative_distance < distance[neighbor]:
                    came_from[neighbor] = current
                    distance[neighbor] = tentative_distance
                    heapq.heappush(open_list, (tentative_distance, neighbor))

        print("Path does not exist!")
        return None

    def a_star(self, map: Map, vehicle, current_node, goal_node):
        open_list = PriorityQueue()
        open_list.put((0, current_node))  # Priority queue stores (f_score, node_id)

        came_from = {}  # Keeps track of the best parent node
        g_score = {current_node: 0}  # Distance from start to each node
        f_score = {current_node: self.estimated_distance(map.get_node(current_node).coordinates,
                                                         map.get_node(goal_node).coordinates)}

        while not open_list.empty():
            # Get the node with the lowest f_score
            _, current = open_list.get()

            # If the goal node is reached, reconstruct the path
            if current == goal_node:
                path = []
                while current in came_from:
                    prev = came_from[current]
                    route = next((r for r, n in map.get_neighbours(prev) if n == current), None)
                    path.append((route, current))
                    current = prev
                vehicle.path = path[::-1]  # Reverse path for correct order
                return vehicle.path

            # Explore neighbors
            for route, neighbor in map.get_neighbours(current):
                if not vehicle.can_pass(route):
                    continue

                # Calculate tentative g_score
                tentative_g_score = g_score[current] + route.distance

                if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    f_score[neighbor] = tentative_g_score + self.estimated_distance(
                        map.get_node(neighbor).coordinates,
                        map.get_node(goal_node).coordinates
                    )
                    open_list.put((f_score[neighbor], neighbor))

        print("Path does not exist!")
        return None



