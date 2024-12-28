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

    def save(self):
        self.visited = True
        if self.critical_window <= 0:
            return False
        return True

    def __str__(self):
        out = "Critical Zone " + self.id + ": " + self.locale
        if self.visited:
            out += " Visited"
        elif self.critical_window >= 0:
            out+= " Critical Windows = " + str(self.critical_window)
        else : out += " Node Blocked"
        return out


    def is_blocked(self):
        if self.critical_window <= 0 and not self.visited:
            return True
        return False