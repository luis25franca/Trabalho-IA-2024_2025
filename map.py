from route import Route
from criticalZone import CriticalZone
from refillingStation import RefillingStation
from queue import PriorityQueue

class Map:
    def __init__(self):
        self.nodes = {} #id_nodo: nodo
        self.routes = {} #id_nodo : [(rota, destino)] Para cada
        self.priorityZones = []  #Lista que contém todos os nodos ordenados pela sua prioridade
        self.refillZones = []
    
    def create_map(self):
        self.add_CriticalZone("Napoles","A", (9,6), 34)

        self.add_CriticalZone("Pompeia","B", (15,3),23)

        self.add_CriticalZone("Partenio","C", (12,9), 16)
        
        self.add_CriticalZone("Maddaloni","D", (10,9), 43)

        self.add_CriticalZone("Portici","E", (12,5), 34)

        self.add_CriticalZone("Afragola","F", (6,7), 56)
        
        self.add_CriticalZone("Bagnoli","G", (6,5), 64)

        self.add_RefillingStation("Bacoli","H", (3,5))
        
        self.add_CriticalZone("Vico Equense","I", (15,2), 12)

        self.add_CriticalZone("Sarno","J", (15,6), 21)

        self.add_CriticalZone("Cava de Tirreni","K", (16,9), 32) #refill idk

        self.add_CriticalZone("Montesarchio", "L", (20,3), 23) #refill idk
        
        self.priorityZones.sort(key=lambda n : n.critical_window)


        self.add_Route("Corso Porta Borsari 121", 0, 0, 3, "H", "G")
        
        self.add_Route("Vico Giganti 143", 1, 0, 4, "H", "F")

        self.add_Route("Via Nolana 61", 0, 0, 7, "G", "E")

        self.add_Route("Piazza della Repubblica 41", 0, 0, 10, "G", "I")

        self.add_Route("Via Nuova Agnano 114", 1, 0, 2, "G", "F")
        
        self.add_Route("Vico Giovanna 48", 1, 0, 4, "F", "A")

        self.add_Route("Via Matteo Schilizzi 71", 1, 0, 5, "F", "D")
        
        self.add_Route("Via San Domenico 110", 1, 0, 4, "A", "D")
        
        self.add_Route("Corso Porta Borsari 77", 2, 0, 5, "A", "C")

        self.add_Route("Corso Vittorio Emanuele 136", 1, 0, 4, "A", "E")

        self.add_Route("Via Foria 10", 1, 0, 2, "D", "C")

        self.add_Route("Via Piave 37", 1, 0, 10, "C", "L")

        self.add_Route("Via Nicola Mignogna 127", 1, 0, 6, "L", "J")
        
        self.add_Route("Via Bolganone 134", 1, 0, 3, "J", "B")
        
        self.add_Route("Via Santa Lucia 128", 2, 0, 3, "J", "K")
        
        self.add_Route("Strada Statale 147", 2, 0, 4, "E", "B")
        
        self.add_Route("Via delle Viole 137", 1, 0, 1, "B", "I")
        
        self.add_Route("Via Venezia 71", 1, 0, 6, "B", "K")
               
        self.add_Route("Via Alessandro Manzoni 85", 1, 0, 7, "I", "K")


    def add_CriticalZone(self, locale, id, coordinates, critical_window):
        node = CriticalZone(locale, id,  coordinates, critical_window)
        self.priorityZones.append(node)
        self.nodes[id] = node

    def add_RefillingStation(self, locale, id, coordinates):
        node = RefillingStation(locale, id, coordinates)
        self.nodes[id] = node
        self.refillZones.append(node)
        
    def add_Route(self, local, terrain, climate, distance, node1, node2):
        route = Route(local, terrain, climate, distance, node1, node2)
        if node1 not in self.routes:
            self.routes[node1] = []
        self.routes[node1].append(( route, node2))
        if node2 not in self.routes:
            self.routes[node2] = []
        self.routes[node2].append(( route, node1))
        
        
    def get_neighbours(self, node_id):
        neighbours = []  # Initialize as an empty list
        for (route, destination) in self.routes[node_id]:
            neighbours.append((route, destination))
        #print(neighbours)
        return neighbours
    
    def get_node(self, node_id):
        return self.nodes[node_id]
    
    def get_route(self,node1_id,node2_id):
        return self.routes[(node1_id,node2_id)]

    def change_route_weather(self, node1_id,node2_id, new_weather : int):
        if(new_weather < 0 or new_weather > 3):
            return None
        route = self.get_route(node1_id,node2_id)
        route.set_weather_condition(new_weather)
        return 1

    def change_weather(self, node, climate):
        if node not in self.nodes.keys():
            return False
        for (route, node) in self.routes[node]:
            if 0<=route.climate <= 3:
                route.set_weather(climate)
        return True

    def block_node(self, node):
        for (route, node) in self.routes[node]:
            route.block_route()
    
    def decrement_critical_window(self):
        for key, value in self.nodes.items():
            if isinstance(value, CriticalZone): #Não sei se dá para colocar o if de baixo aqui em cima já que pode ser uma refilling station
                if not value.visited:
                    value.critical_window -= 1
                    if value.critical_window == 0:
                        self.block_node(key)













