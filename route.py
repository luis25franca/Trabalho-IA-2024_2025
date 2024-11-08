from node import Node
from terrain import Terrain
from climate import Climate

class Route:
    def __init__(self, locale : str, id : str, terrain : Terrain, climate : Climate, distance, node1 : Node, node2 : Node):
        self.locale = locale
        self.id = id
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

    def set_weather_condition(self, weather):
        self.weather = weather

    def get_weather_condition(self):
        return self.weather
    