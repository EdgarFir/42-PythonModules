import sys
import math

class CoordsError(Exception):
    pass

class NegativeCoordError(CoordsError):
    pass

class SizeCoordsError(CoordsError):
    pass

import math

class Point:
    def __init__(self, coords: str) -> None:
        """
        Initialize 3D Point with coordinates in a string
        divided by ',' e.g "3,4,6"
        """
        x, y, z = Point.parse_coords(coords)
        self.__x = x
        self.__y = y
        self.__z = z

    def get_coords(self) -> tuple[int, int, int]:
        """
        Returns a tuple 3D point coordinates (x, y, z)
        """
        return self.__x, self.__y, self.__z

    @staticmethod
    def calc_dist(p1, p2) -> float:
        """
        Calculate the distance between two 3D points.

        :param pos1: First 3D point
        :param pos2: Second 3D point

        :returns:
            - Calculated distance using 3D euclidean distance.
        """
        x1, y1, z1 = p1.get_coords()
        x2, y2, z2 = p2.get_coords()
        return math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)

    @staticmethod
    def parse_coords(arg: str) -> tuple[int, int, int]:
        """
        Validate argument passed by user containing 3D coordinates e.g "3,4,5".
        Splitting ',' creates a list, ensure list has 3 values that are numerics.

        :param arg: Coordinates passed by user.

        :return:
            Tuple containing x, y and z coordinates.
        """
        coords = arg.split(',')
        if len(coords) != 3:
            raise SizeCoordsError("bad number of coordinates")

        values = []
        for c in coords:
            n = int(c)
            if n < 0:
                raise NegativeCoordError("only positive numeric values allowed")
            values.append(n)

        return tuple(values)

def print_error(e):
    e_type = type(e)
    e_args = e.args

    if e_type is ValueError:
        print(f"Error parsing coordinates: {e}")
    else:
        print(f"{e}")
    print(f"Error details - Type: {type(e).__name__}, Args: {e.args}")

def main():
    """ Main execution """

    if len(sys.argv) != 2:
        print("Usage: ./program "/x,y,z/" e.g (3, 4, 5)")
        return 1
    p1 = Point("0,0,0")
    p2 = Point("10,20,5")
    print(f"Position created: {p2.get_coords()}")
    print(f"Distance between {p1.get_coords()} and {p2.get_coords()}: {Point.calc_dist(p1, p2):.2f}\n")
    coords = "3,4,0"
    print(f"Parsing coordinates: \"{coords}\"")
    try:
        p3 = Point(coords)
    except ValueError as e:
        print_error(e)
        return 1
    except (SizeCoordsError, NegativeCoordError) as e:
        print_error(e)
        return 1
    print(f"Parsed position: {p3.get_coords()}")
    print(f"Distance between {p1.get_coords()} and {p3.get_coords()}: {Point.calc_dist(p1, p3)}\n")
    print(f"Parsing invalid coordinates: \"{sys.argv[1]}\"\n")
    try:
        p3 = Point(sys.argv[1])
    except ValueError as e:
        print_error(e)
    except (SizeCoordsError, NegativeCoordError) as e:
        print_error(e)
    print()
    print("Unpacking demonstration: ")
    p3_x, p3_y, p3_z = p3.get_coords()
    print(f"Player at x={p3_x}, y={p3_y}, z={p3_z}")
    print(f"Coordinates: X={p3_x}, Y={p3_y}, Z={p3_z}")

if __name__ == "__main__":
    main()


