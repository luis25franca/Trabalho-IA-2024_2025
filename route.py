from node import Node
from terrain import Terrain
from climate import Climate

class Route:
    def __init__(self, locale : str, terrain : Terrain, climate : Climate, distance, node1, node2):
        self.locale = locale
        self.terrain = terrain
        self.climate = climate
        self.distance = distance
        self.node1 = node1
        self.node2 = node2

    def set_distance(self, distance):
        self.distance = distance

    def get_distance(self):
        return self.distance

    def set_terrain(self, terrain):
        self.terrain = terrain

    def set_weather(self, climate):
        self.climate = climate

    def get_weather(self):
        return self.climate

    def block_route(self):
        self.climate = 3

    def __str__(self):
        if self.climate == 3:
            return "Blocked"
        else:
            match self.terrain:
                case 0: terrain = "Terrain: SEA "
                case 1: terrain = "Terrain: PLAINS "
                case 2: terrain = "Terrain: MOUNTAINS "
                case _: terrain = ""
            match self.climate:
                case 0: climate = "Climate: CLEAR"
                case 1: climate = "Climate: STORM"
                case 2: climate = "Climate: ASH CLOUD"
                case _: climate = ""
            return terrain + climate
    