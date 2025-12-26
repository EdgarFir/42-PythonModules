class Plant:
    """
        Blueprint for plant.
    """
    def __init__(self, name: str, height: int, age: int):
        """
            Init plant with name, height and age.
            
            :param self: self plant
            :param name: name of plant
            :type name: str
            :param height: height of plant in centimeters
            :type height: int
            :param age: age of plant in days
            :type age: int
        """

        self.name = name
        self.height = height
        self._age = age

    def grow(self):
        """
            Increment plant height.
        
            :param self: Description
        """
        self.height += 1

    def age(self):
        """
            Increment plant age.
        
            :param self: self plant
        """
        self._age += 1

    def get_info(self):
        """
            Print plant information.
        
            :param self: self plant
        """

        msg = f"{self.name.capitalize()}: {self.height}cm, {self._age} days old"
        print(msg)

def simulate_week(plant: Plant):
    """
        Simulate a week of a plant life: his grow and age

        :param plant: object plant
        :type plant: Plant
    """
    day = 1
    height_before_simulation = plant._age
    print("=== Day 1 ===")
    plant.get_info()
    while day < 7:
        plant.age()
        plant.grow()
        day += 1
    print("=== Day 7 ===")
    plant.get_info()
    height_diff = plant._age - height_before_simulation
    print(f"Grow this week: +{height_diff}cm")

if __name__ == "__main__":
    p1 = Plant("rose", 25, 30)

    simulate_week(p1)