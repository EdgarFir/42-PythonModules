class Plant:
	def __init__(self: object, name: str, height: int) -> None:
		self.name = name
		self.__height = height

	def get_height(self):
		""" return height """

		return self.__height

	def grow(self):
		""" Grow plant height """

		self.__height += 1
		print(f"{self.name.capitalize()} grew 1cm")

	def get_info(self):
		""" Return plant info """

		return f"- {self.name.capitalize()}: {self.__height}cm"

	@classmethod
	def create_default_plant(cls):
		""" Create default plant with class method """

		return cls("oak tree", 100)

class FloweringPlant(Plant):
	""" Class that inherits from Plant """

	def __init__(self: object, name: str, height: int, color: str) -> None:
		""" 
			Instance FloweringPlant object using base class super() 
		"""

		super().__init__(name, height)
		self.__color = color

	def get_info(self):
		""" Return plant information """

		return f"{super().get_info()}, {self.__color} flowers (blooming)"
	
	def get_color(self):
		""" Return color """

		return self.__color
	
	def set_color(self, color: str):
		""" 
			Set color

			:param self: self object
			:type self: object
			:param color: color to set
			:type color: int 
		"""

		self.__color = color


class PrizeFlower(FloweringPlant):
	""" Class that inherits from FloweringPlant """

	def __init__(self, name: str, height: int, color: str, prize_points: int) -> None:
		"""
			Init instance of PrizeFlower using super().
			
			:param self: self object
			:param name: name of prize flower
			:type name: str
			:param color: color of prize flower
			:type color: str
			:param prize: prize points of prize flower
			:type prize: int
		"""

		super().__init__(name, height, color)
		self.__prize_points = prize_points
	
	def get_info(self):
		""" Return plant information """

		return f"{super().get_info()}, Prize points: {self.__prize_points}"
	
	def get_prize_points(self):
		""" Return prize points"""

		return self.__prize_points

	def set_prize_points(self, prize_points):
		"""
			Set prize points
		
			:param self: self object
			:type self: object
			:param prize_points: prize points to set
			:type prize_points: int
		"""

		self.__prize_points = prize_points

class Garden:
	def __init__(self, name):
		"""
			Instance garden object with name of a list of plants.
		
			:param self: self object
			:type self: object
			:param name: name of the garden
			:type name: str
		"""

		self.name = name
		self.__plants = []

	def add_plant(self, plant: Plant):
		""" 
			Add Plant to list of plants

			:param self: self object
			:type self: object
			:param plant: Plant to insert
			:type plant: Plant
		"""

		self.__plants.append(plant)
		print(f"Added {plant.name.capitalize()} to {self.name.capitalize()}'s garden")

	def grow_plants(self):
		""" Itherate garden and grow each plant """

		print(f"{self.name.capitalize()} is helping all plants to grow...")
		for plant in self.__plants:
			plant.grow()

	def get_plants_info(self):
		""" Display plants information """

		for plant in self.__plants:
			print(plant.get_info())

	def get_plants(self):
		""" Return list of plants """
		
		return self.__plants


class GardenManager:
	def __init__(self):
		self.__gardens = []
		self.stats = self.GardenStats(self)

	def add_garden(self, garden: Garden):
		"""
			Add garden to manage

			:param garden: garden to add
			:type garden: Garden
		"""

		id = len(self.__gardens) + 1
		self.__gardens.append({"id": id, "garden": garden})
		garden_metrics_def = {
			"id": id,
			"plants": garden.get_plants(),
			"total_growth": 0,
			"plants_added": 0,
			"score": 0,
			"plants_types": {
				"regular": 0,
				"flowering": 0,
				"prize_flowers": 0
			}
		}
		self.stats.get_garden_stats().append(garden_metrics_def)

	def find_garden(self, name: str) -> Garden:
		"""
			Find for garden in list of gardens by name
		
			:param self: self object
			:param name: name of the garden
			:type name: str
		"""

		for garden in self.__gardens:
			if name == garden["garden"].name:
				return garden
		return None

	def grow_garden(self, name: str):
		""" Find garden by name and grow garden """

		garden = self.find_garden(name)
		if garden:
			garden["garden"].grow_plants()
			self.stats.update_garden_growth_stat(garden["id"], len(garden["garden"].get_plants()))
		else:
			print(f"ERROR: garden not found")

	def add_plant_to_garden(self, name: str, plant: Plant):
		"""
			Find garden by name and add plant

			:param self: self object
			:param name: garden name
			:param plant: object Plant
		"""

		garden = self.find_garden(name)
		if garden:
			garden["garden"].add_plant(plant)
			self.stats.add_garden_plant_stat(garden["id"], plant)
		else:
			print(f"ERROR: garden not found")

	def display_report(self, name: str) -> None:
		"""
			Display report about garden
			
			:param self: self object
			:param name: name of the garden
		"""

		garden = self.find_garden(name)
		if not garden:
			return
		garden["garden"].get_plants_info()
		self.stats.display_garden_stats(garden["id"])

	def get_gardens(self):
		""" Return list of gardens """

		return self.__gardens

	def create_garden_network(self):
		""" Create garden network and displays information """

		height_test = True
		garden_scores_msg = "Garden scores - "
		scores_msg_lst = []

		for garden in self.__gardens:
			if height_test:
				height_test = self.stats.validate_height(garden)
			garden_score = self.stats.get_garden_score(garden)
			scores_msg_lst.append(f"{garden['garden'].name.capitalize()}: {garden_score}")

		print(f"Height validation test: {height_test}")
		print(garden_scores_msg + " ".join(scores_msg_lst))
		print(f"Total gardens managed: {self.stats.get_gardens_managed()}")

	class GardenStats:
		""" Analyze and save garden stats """
		def __init__(self, manager):
			self.manager = manager
			self.__gardens_stats = []

		def add_garden_plant_stat(self, id: int, plant: object) -> None:
			"""
				Change garden plant types metrics and contabilitzation and update score
				
				:param self: self objetc
				:param id: garden id
				:param plant_type: plant type
			"""

			self.__gardens_stats[id - 1]["plants_added"] += 1
			if isinstance(plant, PrizeFlower):
				self.__gardens_stats[id - 1]["plants_types"]["prize_flowers"] += 1
				score = 60
			elif isinstance(plant, FloweringPlant):
				self.__gardens_stats[id - 1]["plants_types"]["flowering"] += 1
				score = 35
			elif isinstance(plant, Plant):
				self.__gardens_stats[id - 1]["plants_types"]["regular"] += 1
				score = 20
			self.__gardens_stats[id - 1]["score"] += score + plant.get_height()

		def update_garden_growth_stat(self: object, id: int, growth: int) -> None:
			""" Update garden growth stats """
			self.__gardens_stats[id - 1]["total_growth"] += growth
			self.__gardens_stats[id - 1]["score"] += growth

		def display_garden_stats(self, id: int):
			"""
				Return garden main status based on garden id
				
				:param self: self object
				:param id: garden id
			"""

			garden_metrics = self.__gardens_stats[id - 1]
			total_growth = garden_metrics["total_growth"]
			plants_added = garden_metrics["plants_added"]
			regular_plants = garden_metrics["plants_types"]["regular"]
			flowering_plants = garden_metrics["plants_types"]["flowering"]
			prize_plants = garden_metrics["plants_types"]["prize_flowers"]

			print(f"Plants added: {plants_added}, Total growth: {total_growth}")
			print(f"Plant types: {regular_plants} regular, {flowering_plants} flowering, {prize_plants} prize flowers")

		def get_gardens_managed(self) -> int:
			""" Returns total of gardens managed """
			return len(self.__gardens_stats)

		def get_garden_score(self, garden: dict):
			""" 
				Calculate and return garden score
			"""

			garden_stats = self.__gardens_stats[garden["id"] - 1]

			return garden_stats["score"]
		
		def get_garden_stats(self) -> list:
			""" Return garden stats """

			return self.__gardens_stats

		@staticmethod
		def validate_height(garden: Garden) -> bool:
			""" 
				Validate garden plants height

				Returns:
					False if height <= 0
					True otherwise
	
			"""

			for plant in garden["garden"].get_plants():
				if plant.get_height() <= 0:
					return False
			return True


if __name__ == "__main__":
	print("=== Garden Management System Demo ===")
	print()
	
	gm = GardenManager()
	ga = Garden("alice")
	gm.add_garden(ga)
	
	pl = Plant("oak tree", 100)
	fp = FloweringPlant("rose", 25, "red")
	pf = PrizeFlower("sunflower", 50, "yellow", 10)
	
	# Add plants to garden
	gm.add_plant_to_garden("alice", pl)
	gm.add_plant_to_garden("alice", fp)
	gm.add_plant_to_garden("alice", pf)
	print()

	gb = Garden("bob")
	pl2 = Plant("oak tree", 50)
	fp2 = FloweringPlant("rose", 10, "red")
	pf2 = PrizeFlower("sunflower", 25, "yellow", 5)

	gm.add_garden(gb)

	# Grow plants
	gm.grow_garden("alice")
	print()

	# display alice report
	gm.display_report("alice")
	print()

	gm.create_garden_network()
