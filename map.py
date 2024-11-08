from route import Route
from criticalZone import CriticalZone
from refillingStation import RefillingStation


class Map:
    def __init__(self):
        self.nodes = {} #id_nodo: nodo
        self.Routes = {} #id_nodo : [(rota, destino)] Para cada
    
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
        

        self.add_Route("Corso Porta Borsari 121", 0, 1, 100, "H", "G")
        
        self.add_Route("Vico Giganti 143", 1, 0, 200, "H", "F")

        self.add_Route("Via Nolana 61", 0, 0, 300, "G", "E")

        self.add_Route("Piazza della Repubblica 41", 0, 1, 500, "G", "I")

        self.add_Route("Via Nuova Agnano 114", 1, 0, 100, "G", "F")
        
        self.add_Route("Vico Giganti 48", 1, 1, 150, "F", "A")

        self.add_Route("Via Matteo Schilizzi 71", 1, 0, 200, "F", "D")
        
        self.add_Route("Via San Domenico 110", 1, 0, 200, "A", "D")
        
        self.add_Route("Corso Porta Borsari 77", 2, 2, 300, "A", "C")

        self.add_Route("Corso Vittorio Emanuele 136", 1, 2, 200, "A", "E")

        self.add_Route("Via Foria 10", 1, 1, 100, "D", "C")

        self.add_Route("Via Piave 37", 1, 0, 250, "C", "L")

        self.add_Route("Via Nicola Mignogna 127", 2, 0, 200, "L", "J")
        
        self.add_Route("Via Bologna 134", 1, 0, 150, "J", "E")
        
        self.add_Route("Via Santa Lucia 128", 2, 0, 300, "J", "K")
        
        self.add_Route("Strada Statale 147", 2, 2, 200, "E", "B")
        
        self.add_Route("Via delle Viole 137", 1, 1, 100, "B", "I")
        
        self.add_Route("Via Venezia 71", 1, 0, 200, "B", "K")
               
        self.add_Route("Via Alessandro Manzoni 85", 0, 1, 250, "I", "K")



    
    def add_CriticalZone(self, id, locale, coordinates, critical_window):
        node = CriticalZone(locale, id,  coordinates, critical_window)
        self.nodes[id] = node

    def add_RefillingStation(self, id, locale, coordinates):
        node = RefillingStation(locale, id, coordinates)
        self.nodes[id] = node
        
    def add_Route(self, local, terrain, climate, distance, node1, node2):
        route = Route(local, terrain, climate, distance, node1, node2)
        self.routes[node1].append(( route, node2))
        self.routes[node2].append(( route, node1))
        
        
    def get_neighbours(self, node_id):
        neighbours = [tuple()]
        for (route, destination) in self.routes[node_id]:
            neighbours.append((route,destination))
        return neighbours











