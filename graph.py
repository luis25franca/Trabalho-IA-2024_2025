import math
from queue import Queue

import networkx as nx
import matplotlib.pyplot as plt
from node import Node

class Graph:
    def __init__(self):
        self.nodes = []
        self.graph = {}
        self.heuristics = {}
    
    def __str__(self):
        out = ""
        for key in self.graph.keys():
            out = out + "node" + str(key) + ": " + str(self.graph[key]) + "\n"
        return out 

    def get_nodes(self):
        return self.nodes

    def get_node_by_name(self, name):
        search_node = Node(name)
        for node in self.nodes:
            if node == search_node:
                return node
        return None

    def add_edge(self, node1, node2, weight):
        n1 = Node(node1)
        n2 = Node(node2)

        if (n1 not in self.nodes):
            n1_id = len(self.nodes)
            n1.set_id(n1_id)
            self.nodes.append(n1)
            self.graph[node1] = []
        else:
            n1 = self.get_node(node1)
        if (n2 not in self.nodes):
            n2_id = len(self.nodes)
            n2.set_id(n2_id)
            self.nodes.append(n2)
            self.graph[node2] = []
        else:
            n2 = self.get_node(node2)
    
        self.graph[node1].append((node2, weight))
        self.graph[node2].append((node1, weight))

    def add_heuristic(self, node, estimate):
        n1 = Node(node)
        if n1 in self.nodes:
            self.heuristics[node] = estimate

    def get_heuristic(self, node):
        if node not in self.heuristics.keys():
            return 1000
        else:
            return (self.heuristics[node])

    def draw(self):
        list_vert = self.nodes
        graph = nx.Graph()
    
        for node in list_vert:
            n = node.getName()
            graph.add_node(n)
            for (adjacent, distance) in self.graph[n]:
                graph.add_edge(n, adjacent, distance)

        pos = nx.spring_layout(graph)
        nx.draw_networkx(graph, pos, with_labels=True, font_weight='bold')
        labels = nx.get_edge_attributes(graph, 'distance')
        nx.draw_networkx_edge_labels(graph, pos, edge_labels=labels)

        plt.draw()
        plt.show()


#para adicionar depois se necessario:
#get_arc_cost
#calculate_cost
#get_neighbours
