class Route:
    def __init__(self, locale : str, id : str, terrain, climate, node1, node2 ):
        self.locale = locale
        self.id = id
        self.terrain = terrain
        self.climate = climate
        self.node1 = node1
        self.node2 = node2

    def setDistance(self, distance):
        self.distance = distance

    def getDistance(self):
        return self.distance

    def getTerrain(self):
        return self.max_fuel

    def setTerrain(self, terrain):
        self.terrain = terrain

    def setWeatherCondition(self, weather):
        self.weather = weather

    def getWeatherCondition(self):
        return self.weather