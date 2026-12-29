from typing import List, Dict
import sys
from utils.errors import ParseError
import re

class MapFileParser():
    def read_file(self) -> List[str]:
        """
            Opens the file given as argument, reads it, saves it to the
            content and returns it
        """
        with open(sys.argv[1]) as file:
            content = []
            for i in file:
                content.append(i)
        return content

    def nb_drones(self, content: List[str]) -> int:
        drones: int = 0
        drones_line: str = ""
        temp_list = []
        duplicate_flag = 0

        for value in content:
            if value.startswith('nb_drones:') and duplicate_flag == 0:
                drones_line = value
                content.remove(value)
                duplicate_flag = 1
            elif value.startswith('nb_drones:') and duplicate_flag == 1:
                raise ParseError(
                    "nb_drones value was given more then one time")
        
        if not drones_line:
            raise ParseError(
                "Number of drones not given or given incorrectly")

        temp_list = drones_line.split(':')
        drones = int(temp_list[1])
        if drones < 1:
            raise ParseError(
                "Number of drones cannot be equal to zero or negative"
            )
        return drones

    def def_zones(self, content: list) -> Dict:
        dup_flag = False
        start_hub_line = ""

        zone = {
            'start_hub': {
                'start': (0, 0),
                'color': "",
            },
            'hub': [{
                # waypoints will be added on parsing
                'color': "",
                'max_drones': 0
            }],
            'end_hub': {
                'goal': (0,0),
                'color': ""
            }
        }

        for value in content:
            if value.startswith('start_hub:') and dup_flag is False:
                start_hub_line = value
            elif value.startswith('start_hub:') and dup_flag is True:
                raise ParseError("start_hub was given more than one time")
        if not start_hub_line:
            raise ParseError("start_hub value not given o given incorrectly")
        
        # print(start_hub_line)




        return zone



    
            


if __name__ == "__main__":
    parser = MapFileParser()

    content = parser.read_file()
    parser.nb_drones(content)
    parser.def_zones(content)
    # print(content)
