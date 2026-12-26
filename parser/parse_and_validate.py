from typing import List
import sys

class MapFileParser():
    def read_file(self) -> List[str]:
        """
            Opens the file given as argument, reads it, saves it to the
            content and returns it
        """
        try:
            with open(sys.argv[1]) as file:
                content = []
                for i in file:
                    content.append(i)
        except Exception as e:
            print(
                f"Error on parsing the map: {sys.argv[1]}",
                f"deatiles of error: {e}"
            )
        else:
            return content

    def nb_drones(self, content: List[str]) -> int:
        drones: int = 0
        drones_line: str = ""

        for value in content:
            if value.startswith('nb_drones:'):
                drones_line = value

        print(drones_line)
        return drones


    
            


if __name__ == "__main__":
    parser = MapFileParser()

    content = parser.read_file()
    parser.nb_drones(content)
    # print(content)
