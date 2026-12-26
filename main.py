from typing import Tuple, List
from utils.zones import ZoneType

class Zone():
    type_of_node: ZoneType
    cords: Tuple = (-1,-1)
    color: str = "blue"
    max_drones: int = 1

class Drone():
    drone_id: int = 0
    current_pos: Zone
    next_pos: Zone
    prev_pos: Zone


class CordinateSystem():
    number_of_drones: int = 0
    path: List = []
    start_hub: Zone
    hubs: List = []
    end_hub: Zone

class FlyIn():
    pass

if __name__ == "__main__":
    print('hello')
