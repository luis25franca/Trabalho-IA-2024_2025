from enum import Enum

class Terrain(Enum):
    SEA = 0        # Só helicopteros passam
    PLAIN = 1      # Ambos passam com facilidade
    MOUNTAINS = 2  # Helicopteros passam com facilidade, trucks são atrasados
    