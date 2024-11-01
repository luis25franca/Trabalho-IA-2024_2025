from route import Route

class Node:
    def __init__(self, locale : str, id : str, coordinates : tuple[int, int], routes : dict[Node, Route]):
        self.id = id
        self.locale = locale
        self.coordinates = coordinates
        self.routes = routes
        

    def __str__(self):
        return "node " + self.locale

    def __repr__(self):
        return "node " + self.locale

    def setId(self, id):
        self.id = id

    def getId(self):
        return self.id

    def getName(self):
        return self.locale

    def __eq__(self, other):
        return self.locale == other.locale

    def __hash__(self):
        return hash(self.locale)
