from typing import List, Dict
import sys
# from utils.errors import ParseError
import re

class ParseError(Exception):
    def __init__(self, message: str) -> None:
        self.message = message

class DuplicateValueError(Exception):
    def __init__(self, message: str) -> None:
        self.message = message

class MapFileParser():
    @staticmethod
    def check_inline_comment(line: str) -> bool:
        if '#' in line:
            line_splitted = line.split('#')
            return line_splitted[0]
        return line[:-1]


    def read_file(self) -> Dict:
        """
            Opens the file given as argument, reads it, saves it to the
            content and returns it
        """
        content = {}
        with open(sys.argv[1]) as file:
            raw_content = []
            for i, v in enumerate(file):
                content[i] = v


        return content


    @staticmethod
    def parse_hubs(line: str) -> dict:
        zone = {}
        pattern = (
            r"(?P<type>\w+)"
            r":\s+(?P<name>\w+)"
            r"\s+(?P<x>-?\d+)"
            r"\s+(?P<y>-?\d+)"
            r"(?:\s+\[(?P<metadata>[^\]]+)\])?"
        )
        meta_data_pattern = (
             r"(?:(?P<key>\w+)=(?P<value>\w+)\s*)+"
        )

        match = re.match(pattern, line)
        if match:
            res = match.groupdict()
            zone = {
                'type': res['type'], 
                'name': res['name'],
                'cords': (int(res['x']), int(res['y'])),
            }

            if res['metadata']:
                meta_data_list = {}
                meta = res['metadata'].split()
                for i in meta:
                    meta_data = re.match(meta_data_pattern, i)
                    if meta_data:
                        mdata = meta_data.groupdict()
                        meta_data_list[mdata['key']] =  mdata['value']
                zone['meta_data'] = meta_data_list
            else:
                raise ParseError(
                    f"Meta data for {zone['type']} was not given or given"
                    "incorrectly, correct sample = [key=value]"
                )
        else:
            raise ParseError(
                f"Error in parsing zone hubs, correct sample: "
                "\'hub type: hub_name x, y  metadata[key=value]\'"
            )
        return zone


    def def_zones(self, content: list) -> Dict:
        hubs = []
        start_counter = 0
        end_counter = 0
        for i in content:
            if i.startswith(("start_hub:", "hub:", "end_hub:")):
                hubs.append(self.parse_hubs(i))
        

        i = 0
        while i < len(hubs):
            if hubs[i]['type'] == 'start_hub':
                start_counter += 1
            elif hubs[i]['type'] == 'end_hub':
                end_counter += 1
            i += 1

        if start_counter > 1:
            raise ParseError("Start hub cordinates given more than one time")
        elif start_counter < 1:
            raise ParseError("Start hub cordinates wasnt found")

        if end_counter > 1:
            raise ParseError("End hub cordinates given more than one time")
        elif end_counter < 1:
            raise ParseError("End hub cordinates wasnt found")    

        return hubs


    def nb_drones(self, content: dict) -> int:
        flag = False
        first_line_flag = {}
        nb_drones = {}

        pattern = (r"^(nb_drones:)\s*(-?\d+)\s*(?:#.*)?$")
        first_line_flag['flag'] = False
    
        for k, v in content.items():
            if v.startswith('#') or v == "\n":
                continue
            match = re.match(pattern, v)
            if not match and flag is False:
                first_line_flag['flag'] = True
                first_line_flag['index'] = k
                first_line_flag['value'] = v
            elif match and flag is False:
                flag = True
                nb_drones['drones'] = match.group(2)
                nb_drones['index'] = k
                nb_drones['value'] = v
            elif match and flag is True:
                raise DuplicateValueError(
                    f"Error nb_drones given second time in line {k + 1}"
                )

        if flag is False:
            raise ParseError(
                "Number of drones not given or given incorrectly")
        if first_line_flag['flag'] is True:
            raise ParseError(
                "The first meaningfull line must define the number of drones, "
                f"given: {first_line_flag['value']}"
                f" in line: {first_line_flag['index']}"
            )
        elif int(nb_drones['drones']) < 1:
            raise ParseError(
                "Number of drones cannot be equal to zero or negative"
                f" given {nb_drones['drones']} in line {nb_drones['index']}"
            )
        return int(nb_drones['drones'])



    
            


if __name__ == "__main__":
    parser = MapFileParser()

    content = parser.read_file()
    # nb = parser.nb_drones(content)
    # hubs = parser.def_zones(content)
    # for i in content.values():
    #     print(i)
    nb = parser.nb_drones(content)
    print(nb)
    # for k, v in content.items():
    #     print(f"line {k}: {v}")
