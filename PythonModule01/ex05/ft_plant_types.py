class Plant:
    """
        Blueprint for plant.
    """
    def __init__(self, name: str):
        """ 
            Initialize class base Plant with 1 public attr and 2 private attr. 
            Display creation message
        """

        self.name = name
        self.__age = 0
        self.__height = 0
        print(f"Plant created: {self.name.capitalize()}")

    def grow(self):
        """ Increment height """
        self.__height += 1

    def age(self):
        """ Increment age """
        self.__age += 1

    def get_info(self):
        """ Return self info """
        msg = f"{self.name.capitalize()}: ({self.__height}cm, {self.__age} days)"
        return msg

    def get_age(self):
        """ Return age """
        return self.__age

    def get_height(self):
        """ Return height """
        return self.__height
    
    def set_age(self, age):
        """ Set age if not negative, else display error message """
        if age >= 0:
            self.__age = age
            print(f"Age updated: {age} days [OK]")
        else:
            print(f"Invalid operation attempted: age {age} days [REJECTED]")
            print("Security: Negative age rejected")

    def set_height(self, height):
        """ Set height if not negative, else display error message """
        if height >= 0:
            self.__height = height
            print(f"Height updated: {height}cm [OK]")
        else:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")
    
    def get_base_info(self):
        return f"{self.__height}cm, {self.__age} days"

class Flower(Plant):
    def __init__(self, name):
        """ Inherits from Plant class base and call parent setup with super() """
        super().__init__(name)
        self.__color = ""

    def bloom(self):
        """ Display special ability """
        print(f"{self.name.capitalize()} is blooming beautifully!")

    def get_info(self):
        """ Return self info """
        intro = f"{self.name.capitalize()} (Flower): "
        attrs = f"{super().get_base_info()}, {self.__color} color"
        return intro + attrs

    def get_color(self):
        """ Return color """
        return self.__color

    def set_color(self, color: str):
        """ Set color """
        if color:
            self.__color = color
        else:
            print(f"Invalid operation attempted: empty color [REJECTED]")
            print("Security: Empty color rejected")

class Tree(Plant):
    def __init__(self, name):
        """ Inherits from Plant class base and call parent setup with super() """
        super().__init__(name)
        self.__trunk_diameter = 0

    def produce_shade(self):
        """ Display special ability """
        print(f"{self.name.capitalize()} provides 78 meters of shade")

    def get_info(self):
        """ Return self info """
        intro = f"{self.name.capitalize()} (Tree): "
        attrs = f"{super().get_base_info()}, {self.__trunk_diameter}cm diameter"
        return intro + attrs

    def get_trunk_diameter(self):
        """ Return trunk diameter """
        return self.__trunk_diameter

    def set_trunk_diameter(self, trunk_diameter: int):
        """ Set trunk diameter """
        if trunk_diameter >= 0:
            self.__trunk_diameter = trunk_diameter
        else:
            print(f"Invalid operation attempted: {trunk_diameter}cms [REJECTED]")
            print("Security: negative trunk diameter rejected")

class Vegetable(Plant):
    def __init__(self, name):
        """ Inherits from Plant class base and call parent setup with super() """
        super().__init__(name)
        self.__harvest_season = ""

    def nutritional_value(self):
        """ Display special ability """
        print(f"{self.name.capitalize()} is rich in vitamin C")

    def get_info(self):
        """ Return self info """
        intro = f"{self.name.capitalize()} (Vegetable): "
        attrs = f"{super().get_base_info()}, {self.__harvest_season} harvest"
        return intro + attrs

    def get_harvest_season(self):
        """ Return harvest season """
        return self.__harvest_season

    def set_harvest_season(self, harvest_season: str):
        """ Set harvest season """
        if harvest_season:
            self.__harvest_season = harvest_season
        else:
            print(f"Invalid operation attempted: empty harvest season [REJECTED]")
            print("Security: empty harvest season rejected")



if __name__ == "__main__":
    f = Flower("rose")
    f.set_age(30)
    f.set_height(25)
    f.set_color("red")
    print(f.get_info())
    f.bloom()
    print()
    t = Tree("oak")
    t.set_age(1825)
    t.set_height(500)
    t.set_trunk_diameter(80)
    print(t.get_info())
    t.produce_shade()
    print()
    v = Vegetable("tomato")
    v.set_age(90)
    v.set_height(80)
    v.set_harvest_season("summer")
    print(v.get_info())
    v.nutritional_value()
