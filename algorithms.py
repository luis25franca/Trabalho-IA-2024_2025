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
                if vehicle.stack[i] in neighbour and vehicle.can_pass(neighbour[0]):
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
            if not vehicle.already_visited(next_node_id) and vehicle.can_pass(route):
                next_node = map.get_node(next_node_id)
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
            if not vehicle.already_visited(next_node_id) and vehicle.can_pass(route):
                next_node = map.get_node(next_node_id)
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
                    #print(f"ESTE E O TRAVEL TIME: {tt} da rota de {route.node1} a {route.node2}")
                    if best_choice > tt:
                        best_choice = tt
                        choice = (route, next_node_id)
        if not choice: return self.unstuck(vehicle, neighbours)
        else: return choice

    def dfs(self, map: Map, vehicle, chosen_path):
        current_node = vehicle.get_node()
        goal_node = vehicle.get_goal_node()
        vehicle.stack.clear()
        i=1

        stack = [(current_node, [])]

        while stack:
            node, path = stack.pop()
            if node == goal_node:
                vehicle.path = chosen_path
                return path

            if node not in vehicle.stack:

                vehicle.stack.append(node)

                neighbours = map.get_neighbours(node)
                for neighbour in neighbours:
                    #print(f"{vehicle.can_pass(neighbour[0])} + {neighbour[1]}")
                    i=1
                    if neighbour[1] not in vehicle.stack and vehicle.can_pass(neighbour[0]):
                        i=0
                        chosen_path.append(neighbour)
                        stack.append((neighbour[1], path + [neighbour[1]]))
                        break
                if i==1:
                    n = chosen_path[len(chosen_path)-2]
                    chosen_path.pop()
                    stack.append((n[1],path))
        return None

    def dfs2(self, map: Map, vehicle, chosen_path):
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

                # Retrieve neighbors of the current node
                neighbors = map.get_neighbours(node)

                dead_end = True  # Assume no progress is possible
                for neighbor in neighbors:
                    neighbor_node = neighbor[1]  # Extract the neighboring node
                    if neighbor_node not in vehicle.stack and vehicle.can_pass(neighbor[0]):  # Check if it's unvisited
                        dead_end = False
                        chosen_path.append(neighbor)
                        stack.append((neighbor_node, path + [neighbor_node]))

                if dead_end:
                    # Backtrack: Remove the current node from the stack
                    vehicle.stack.pop()

        return None
    # No path found

    def bfs(self, map: Map, vehicle, chosen_path):
        current_node = vehicle.get_node()
        goal_node = vehicle.get_goal_node()

        # Queue holds tuples of (current node, path to current node)
        queue = deque([(current_node, None)])  # Start node has no parent
        came_from = {}  # Keeps track of how each node was reached
        visited = set()  # Set of visited nodes
        visited.add(current_node)

        while queue:
            node, parent = queue.popleft()  # Dequeue the first item

            # Track how we reached this node
            if parent is not None:
                came_from[node] = parent

            # Check if the goal node is reached
            if node == goal_node:
                # Reconstruct the path
                while node in came_from:
                    prev = came_from[node]
                    route = next((r for r, n in map.get_neighbours(prev) if n == node), None)
                    chosen_path.append((route, node))
                    node = prev
                chosen_path.reverse()
                vehicle.path = chosen_path
                return chosen_path

            # Explore neighbors
            for route, neighbor in map.get_neighbours(node):
                if neighbor not in visited and vehicle.can_pass(route):  # Ensure neighbor is traversable
                    visited.add(neighbor)
                    queue.append((neighbor, node))  # Enqueue neighbor and its parent
        print("Path does not exist!")
        return None

    def unicost(self, map: Map, vehicle, current_node, goal_node):
        # open_list é uma lista de tuplas (rota, nó) que foram visitados, mas cujos vizinhos não foram inspecionados
        open_list = [(None, current_node)]
        closed_list = set()

        # distance contém as distâncias atuais do nó inicial para todos os outros nós
        distance = {current_node: 0}

        # parents contém um mapa de adjacência de todos os nós
        parents = {current_node: current_node}

        # routes_to_node armazena a rota usada para chegar a cada nó
        routes_to_node = {current_node: None}

        while len(open_list) > 0:
            n = None
            route_to_n = None

            # Encontrar um nó com o valor mais baixo de f() - função de avaliação (usando a distância)
            for route, node in open_list:
                if n is None or distance[node] < distance[n]:
                    n = node
                    route_to_n = route

            if n is None:
                return

            # Se o nó atual for o goal_node, começamos a reconstruir o caminho do mesmo até ao nó inicial
            if n == goal_node:
                while parents[n] != n:
                    route_to_n = routes_to_node[n]  # Obtemos a rota para o nó atual
                    vehicle.path.append((route_to_n, n))  # Adiciona a rota e o nó ao caminho
                    n = parents[n]
                vehicle.path.reverse()
                return

            # Para todos os vizinhos do nó atual
            for (route, node) in map.get_neighbours(n):
                if not vehicle.can_pass(route):
                    continue
                # Se o nó não estiver na open_list nem na closed_list, adiciona-o
                if node not in [n for _, n in open_list] and node not in closed_list:
                    open_list.append((route, node))
                    parents[node] = n
                    routes_to_node[node] = route  # Armazena a rota para o nó
                    distance[node] = distance[n] + vehicle.travel_time(route)
                else:
                    # Se encontrarmos um caminho mais curto para o nó
                    if distance[node] > distance[n] + vehicle.travel_time(route):
                        distance[node] = distance[n] + vehicle.travel_time(route)
                        parents[node] = n
                        routes_to_node[node] = route  # Atualiza a rota para o nó

                        # Se o nó estiver na closed_list, move-o de volta para a open_list
                        if node in closed_list:
                            closed_list.remove(node)
                            open_list.append((route, node))

            # Remove o nó n da open_list e adiciona-o à closed_list porque todos os seus vizinhos foram inspecionados
            open_list = [(route, node) for route, node in open_list if node != n]
            closed_list.add(n)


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
                tentative_g_score = g_score[current] + vehicle.travel_time(route)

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



