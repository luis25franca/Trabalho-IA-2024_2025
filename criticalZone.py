import node

class CriticalZone(node):
    def __init__(self, locale: str, id: str, critical_window):
        super().__init__(locale, id)
        self.critical_window = critical_window

    def setCriticalWindow(self, critical_window):
        self.critical_window = critical_window
    
    def getCriticalWindow(self):
        return self.critical_window
    
    def __str__(self):
        return "Critical Zone " + self.locale