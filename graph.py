
import networkx as nx
from node import Node
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

class Graph:
    def __init__(self):
        self.nodes = [] # Uma lista de objetos do tipo Node
        self.graph = {}

    def __str__(self):
        out = ""
        for key in self.graph.keys():
            out += f"node {key}: {self.graph[key]}\n"
        return out

    def get_nodes(self):
        return self.nodes

    def get_node_by_name(self, name):
        for node in self.nodes:
            if node.id == name:
                return node
        return None

    def add_edge(self, node1_id, node1_locale, node2_id, node2_locale, weight):
        n1 = self.get_node_by_name(node1_id)
        n2 = self.get_node_by_name(node2_id)

        if n1 is None:
            n1_id = node1_id
            n1 = Node(locale=node1_locale, id=n1_id, coordinates=(0, 0))  # Default coordinates for now
            self.nodes.append(n1)
            self.graph[node1_id] = []

        if n2 is None:
            n2_id = node2_id
            n2 = Node(locale=node2_locale, id=n2_id, coordinates=(0, 0))  # Default coordinates for now
            self.nodes.append(n2)
            self.graph[node2_id] = []

        self.graph[node1_id].append((node2_id, weight))
        self.graph[node2_id].append((node1_id, weight))


    def remove_edge(self, node1_id, node2_id):
        if node1_id in self.graph:
            self.graph[node1_id] = [(neighbor, dist) for neighbor, dist in self.graph[node1_id] if neighbor != node2_id]

    def remove_edges(self, node_list):
        for node in node_list:
            for (node2, distance) in self.graph[node]:
                self.remove_edge(node, node2)
                self.remove_edge(node2, node)



    def draw(self, background_image_path="Pompeia.png"):
        graph = nx.Graph()


        for node in self.nodes:
            #graph.add_node(f"{node.get_name()} : {node.id}")
            graph.add_node(node.get_name())
            for adjacent, distance in self.graph[node.id]:
                graph.add_edge(node.get_name(), self.get_node_by_name(adjacent).get_name(), weight=distance)

        pos = {
            "Napoles\nA": (9,6),
            "Pompeia\nB": (15,3),
            "Partenio\nC": (12,9),
            "Maddaloni\nD": (10,9),
            "Portici\nE": (12,5),
            "Afragola\nF": (6,7),
            "Bagnoli\nG": (6,5),
            "Bacoli\nH": (3,5),
            "Vico Equense\nI": (15,2),
            "Sarno\nJ": (15,6),
            "Montesarchio\nK": (20,3),
            "Cava de Tirreni\nL": (16, 9)
        }

        # Set up the plot
        fig, ax = plt.subplots(figsize=(10, 8))

        # Add the background image if provided
        if background_image_path:
            img = mpimg.imread(background_image_path)
            ax.imshow(img, extent=[0, 21, 0, 10], aspect='auto')

        nx.draw_networkx(graph, pos, with_labels=True, font_weight='bold')
        labels = nx.get_edge_attributes(graph, 'weight')
        nx.draw_networkx_edge_labels(graph, pos, edge_labels=labels)

        plt.show()

#para adicionar depois se necessario:
#get_arc_cost
#calculate_cost
#get_neighbours
