class Plant:
    """
        Blueprint for plant.
    """
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self._age = age
        print(f"Created: {self.name.capitalize()} ({self.height}cm, {self._age} days)")

    def grow(self):
        self.height += 1

    def age(self):
        self._age += 1

    def get_info(self):
        msg = f"{self.name.capitalize()}: {self.height}cm, {self._age} days old"
        print(msg)

def create_plants(plants: list):
    """
        Iterate plants, create a Plant and display Plant created information.
        In the end, display the number of plants created.
    
        :param plants: list of dicitionaries with plant info: name, age, height
        :type plants: list
    """

    return [Plant(plant["name"], plant["height"], plant["age"]) for plant in plants]

if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    plants_info = [
        {"name": "rose", "height": 25, "age": 30},
        {"name": "oak", "height": 200, "age": 365},
        {"name": "cactus", "height": 5, "age": 90},
        {"name": "sunflower", "height": 80, "age": 45},
        {"name": "fern", "height": 15, "age": 120}
    ]
    plants_created = create_plants(plants_info)
    print()
    print(f"Total plants created: {len(plants_created)}")
