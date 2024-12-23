from node import Node

class CriticalZone(Node):
    def __init__(self, locale: str, id: str, coordinates : tuple[int, int] , critical_window):
        super().__init__(locale, id,coordinates)
        self.critical_window = critical_window
        self.visited = False

    def set_critical_window(self, critical_window):
        self.critical_window = critical_window
    
    def get_critical_window(self):
        return self.critical_window

    def __str__(self):
        return "Critical Zone " + self.locale