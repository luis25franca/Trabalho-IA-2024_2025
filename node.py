from route import Route

class Node:
    def __init__(self, locale : str, id : str, coordinates : tuple[int, int]):
        self.id = id
        self.locale = locale
        self.coordinates = coordinates
        
    def __str__(self):
        return "node " + self.locale

    def __repr__(self):
        return "node " + self.locale

    def set_id(self, id):
        self.id = id

    def get_id(self):
        return self.id

    def get_name(self):
        return self.locale

    def __eq__(self, other):
        return self.locale == other.locale

    def __hash__(self):
        return hash(self.locale)
