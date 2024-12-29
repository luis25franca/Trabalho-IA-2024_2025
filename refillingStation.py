from node import Node

class RefillingStation(Node):
    def __init__(self, locale: str, id: str, coordinates: tuple[int,int]):
        super().__init__(locale, id, coordinates)

    def __str__(self):
        return f"Refilling Station: {self.id} : {self.locale}"

    def is_blocked(self):
        return False