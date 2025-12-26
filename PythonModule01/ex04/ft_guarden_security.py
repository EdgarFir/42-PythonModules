class Plant:
    """
        Blueprint for plant.
    """
    def __init__(self, name: str):
        self.name = name
        self.__age = 0
        self.__height = 0
        print(f"Plant created: {self.name.capitalize()}")

    def grow(self):
        self.__height += 1

    def age(self):
        self.__age += 1

    def get_info(self):
        msg = f"{self.name.capitalize()}: ({self.__height}cm, {self.__age} days)"
        print(msg)

    def get_age(self):
        return self.__age

    def get_height(self):
        return self.__height
    
    def set_age(self, age):
        if age >= 0:
            self.__age = age
            print(f"Age updated: {age} days [OK]")
        else:
            print(f"Invalid operation attempted: age {age} days [REJECTED]")
            print("Security: Negative age rejected")

    def set_height(self, height):
        if height >= 0:
            self.__height = height
            print(f"Height updated: {height}cm [OK]")
        else:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("rose")
    rose.set_height(25)
    rose.set_age(30)
    print()
    rose.set_height(-5)
    print()
    rose.get_info()
