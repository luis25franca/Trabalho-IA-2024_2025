import math
from queue import Queue

import math
from queue import Queue

import networkx as nx
import matplotlib.pyplot as plt
from node import Node
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

class Graph:
    def __init__(self):
        self.nodes = []
        self.graph = {}
        self.heuristics = {}

    def __str__(self):
        out = ""
        for key in self.graph.keys():
            out += f"node {key}: {self.graph[key]}\n"
        return out

    def get_nodes(self):
        return self.nodes

    def get_node_by_name(self, name):
        for node in self.nodes:
            if node.get_name() == name:
                return node
        return None

    def add_edge(self, node1_locale, node2_locale, weight):
        n1 = self.get_node_by_name(node1_locale)
        n2 = self.get_node_by_name(node2_locale)

        if n1 is None:
            n1_id = len(self.nodes)
            n1 = Node(locale=node1_locale, id=n1_id, coordinates=(0, 0))  # Default coordinates for now
            self.nodes.append(n1)
            self.graph[node1_locale] = []

        if n2 is None:
            n2_id = len(self.nodes)
            n2 = Node(locale=node2_locale, id=n2_id, coordinates=(0, 0))  # Default coordinates for now
            self.nodes.append(n2)
            self.graph[node2_locale] = []

        self.graph[node1_locale].append((node2_locale, weight))
        self.graph[node2_locale].append((node1_locale, weight))

    def add_heuristic(self, node_locale, estimate):
        node = self.get_node_by_name(node_locale)
        if node:
            self.heuristics[node_locale] = estimate

    def get_heuristic(self, node_locale):
        return self.heuristics.get(node_locale, 1000)

    def draw(self, background_image_path="Pompeia.png"):
        graph = nx.Graph()

        for node in self.nodes:
            graph.add_node(node.get_name())
            for adjacent, distance in self.graph[node.get_name()]:
                graph.add_edge(node.get_name(), adjacent, weight=distance)

        pos = {
            "Napoles": (9,6),
            "Pompeia": (15,3),
            "Partenio": (12,9),
            "Maddaloni": (10,9),
            "Portici": (12,5),
            "Afragola": (6,7),
            "Bagnoli": (6,5),
            "Bacoli": (3,5),
            "Vico Equense": (15,2),
            "Sarno": (15,6),
            "Cava de Tirreni": (16,9),
            "Montesarchio": (20,3)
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
