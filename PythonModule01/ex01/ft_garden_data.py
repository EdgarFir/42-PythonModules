class Plant:
    """
        Blueprint for plant.
    """
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age
    def __str__(self):
        return f"{self.name.capitalize()}: {self.height}cm, {self.age} days old"


if __name__ == "__main__":
    p1 = Plant("rose", 25, 30)
    p2 = Plant("sunflower", 80, 45)
    p3 = Plant("cactus", 15, 120)
    plants = [p1, p2, p3]

    print("=== Garden Plant Registry ===")
    for plant in plants:
        print(plant)
