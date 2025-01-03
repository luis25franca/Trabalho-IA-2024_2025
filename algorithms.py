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

        queue = deque([(current_node, None)])
        came_from = {}
        visited = set()
        visited.add(current_node)

        while queue:
            node, parent = queue.popleft()

            if parent is not None:
                came_from[node] = parent

            if node == goal_node:
                while node in came_from:
                    prev = came_from[node]
                    route = next((r for r, n in map.get_neighbours(prev) if n == node), None)
                    chosen_path.append((route, node))
                    node = prev
                chosen_path.reverse()
                vehicle.path = chosen_path
                return chosen_path

            for route, neighbor in map.get_neighbours(node):
                if neighbor not in visited and vehicle.can_pass(route):
                    visited.add(neighbor)
                    queue.append((neighbor, node))

        return None


    def unicost(self, map: Map, vehicle, current_node, goal_node):
        open_list = []
        heapq.heappush(open_list, (0, current_node))

        came_from = {}
        distance = {current_node: 0}

        while open_list:
            current_distance, current = heapq.heappop(open_list)

            if current == goal_node:
                path = []
                while current in came_from:
                    prev = came_from[current]
                    route = next((r for r, n in map.get_neighbours(prev) if n == current), None)
                    path.append((route, current))
                    current = prev
                vehicle.path = path[::-1]
                return vehicle.path

            for route, neighbor in map.get_neighbours(current):
                if not vehicle.can_pass(route):
                    continue

                tentative_distance = current_distance + route.distance

                if neighbor not in distance or tentative_distance < distance[neighbor]:
                    came_from[neighbor] = current
                    distance[neighbor] = tentative_distance
                    heapq.heappush(open_list, (tentative_distance, neighbor))

        return None


    def a_star(self, map: Map, vehicle, current_node, goal_node):
        open_list = PriorityQueue()
        open_list.put((0, current_node))

        came_from = {}
        g_score = {current_node: 0}
        f_score = {current_node: self.estimated_distance(map.get_node(current_node).coordinates,
                                                         map.get_node(goal_node).coordinates)}

        while not open_list.empty():
            _, current = open_list.get()

            if current == goal_node:
                path = []
                while current in came_from:
                    prev = came_from[current]
                    route = next((r for r, n in map.get_neighbours(prev) if n == current), None)
                    path.append((route, current))
                    current = prev
                vehicle.path = path[::-1]
                return

            for route, neighbor in map.get_neighbours(current):
                if not vehicle.can_pass(route):
                    continue

                tentative_g_score = g_score[current] + vehicle.travel_time(route)

                if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                    came_from[neighbor] = current

                    g_score[neighbor] = tentative_g_score
                    f_score[neighbor] = tentative_g_score + self.estimated_distance(
                        map.get_node(neighbor).coordinates,
                        map.get_node(goal_node).coordinates
                    )
                    open_list.put((f_score[neighbor], neighbor))

        return None