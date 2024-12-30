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
        visited = set()
        stack = [(current_node, [])]
        while stack:
            node, path = stack.pop()

            if node == goal_node:
                vehicle.path = path
                return path

            if node not in visited:
                visited.add(node)
                vehicle.stack.append(node)

                neighbors = map.get_neighbours(node)
                has_unvisited = False

                for route, neighbor in neighbors:
                    if neighbor not in visited and vehicle.can_pass(route):
                        chosen_path.append(neighbor)
                        stack.append((neighbor, path + [(route, neighbor)]))
                        has_unvisited = True

                if not has_unvisited and path:
                    chosen_path.pop()
        return None

    def bfs(self, map: Map, vehicle, chosen_path):
        current_node = vehicle.get_node()
        goal_node = vehicle.get_goal_node()

        # A fila armazena tuplos de (nó atual, caminho até ao nó atual)
        queue = deque([(current_node, None)])  # O nó inicial não tem pai
        came_from = {}  # Regista como cada nó foi alcançado
        visited = set()  # Conjunto de nós visitados
        visited.add(current_node)

        while queue:
            node, parent = queue.popleft()  # Retira o primeiro elemento da fila

            # Regista como este nó foi alcançado
            if parent is not None:
                came_from[node] = parent

            # Verifica se o nó de destino foi alcançado
            if node == goal_node:
                # Reconstrói o caminho
                while node in came_from:
                    prev = came_from[node]
                    route = next((r for r, n in map.get_neighbours(prev) if n == node), None)
                    chosen_path.append((route, node))
                    node = prev
                chosen_path.reverse()
                vehicle.path = chosen_path
                return chosen_path

            # Explora os vizinhos
            for route, neighbor in map.get_neighbours(node):
                if neighbor not in visited and vehicle.can_pass(route):  # Garante que o vizinho é atravessável
                    visited.add(neighbor)
                    queue.append((neighbor, node))  # Adiciona o vizinho e o seu pai à fila
        print("O caminho não existe!")
        return None


    def unicost(self, map: Map, vehicle, current_node, goal_node):
        open_list = []
        heapq.heappush(open_list, (0, current_node))  # A fila de prioridade armazena (distância, id_do_nó)

        came_from = {}  # Regista o melhor nó pai
        distance = {current_node: 0}  # Distância do início para cada nó

        while open_list:
            # Obtém o nó com a menor distância (min-heap)
            current_distance, current = heapq.heappop(open_list)

            # Se o nó de destino for alcançado, reconstrói o caminho
            if current == goal_node:
                path = []
                while current in came_from:
                    prev = came_from[current]
                    route = next((r for r, n in map.get_neighbours(prev) if n == current), None)
                    path.append((route, current))
                    current = prev
                vehicle.path = path[::-1]  # Inverte o caminho para a ordem correta
                return vehicle.path

            # Explora os vizinhos
            for route, neighbor in map.get_neighbours(current):
                if not vehicle.can_pass(route):  # Ignora se o veículo não puder passar por esta rota
                    continue

                # Calcula a distância provisória
                tentative_distance = current_distance + route.distance

                # Se for encontrado um caminho mais curto para o vizinho
                if neighbor not in distance or tentative_distance < distance[neighbor]:
                    came_from[neighbor] = current
                    distance[neighbor] = tentative_distance
                    heapq.heappush(open_list, (tentative_distance, neighbor))

        print("O caminho não existe!")
        return None


    def a_star(self, map: Map, vehicle, current_node, goal_node):
        # Inicializa a lista de nós abertos (open_list) como uma fila de prioridade
        # Armazena pares (f_score, node_id), onde f_score é a soma de g_score + heurística
        open_list = PriorityQueue()
        open_list.put((0, current_node))

        # Dicionário para rastrear o melhor nó "pai" para cada nó visitado
        came_from = {}
        # Dicionário que armazena a menor distância do nó inicial até cada nó
        g_score = {current_node: 0}
        # Dicionário que armazena o f_score (g_score + heurística) de cada nó
        f_score = {current_node: self.estimated_distance(map.get_node(current_node).coordinates,
                                                         map.get_node(goal_node).coordinates)}

        # Enquanto houver nós a serem explorados
        while not open_list.empty():
            # Seleciona o nó com o menor f_score da lista aberta
            _, current = open_list.get()

            # Verifica se o nó atual é o nó objetivo
            if current == goal_node:
                # Reconstrói o caminho percorrido até o nó objetivo
                path = []
                while current in came_from:
                    prev = came_from[current]
                    # Encontra a rota que conecta o nó anterior ao nó atual
                    route = next((r for r, n in map.get_neighbours(prev) if n == current), None)
                    path.append((route, current))
                    current = prev
                # Inverte o caminho para que fique na ordem correta
                vehicle.path = path[::-1]
                return

            # Explora os vizinhos do nó atual
            for route, neighbor in map.get_neighbours(current):
                # Verifica se o veículo pode passar pela rota
                if not vehicle.can_pass(route):
                    continue

                # Calcula o g_score temporário para o vizinho
                tentative_g_score = g_score[current] + vehicle.travel_time(route)

                # Atualiza as informações do vizinho se um caminho melhor for encontrado
                if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                    # Define o nó atual como o "pai" do vizinho
                    came_from[neighbor] = current

                    g_score[neighbor] = tentative_g_score
                    f_score[neighbor] = tentative_g_score + self.estimated_distance(
                        map.get_node(neighbor).coordinates,
                        map.get_node(goal_node).coordinates
                    )
                    open_list.put((f_score[neighbor], neighbor))

        print("Caminho não existe!")
        return None




