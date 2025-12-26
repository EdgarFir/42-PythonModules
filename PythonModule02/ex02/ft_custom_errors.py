class GardenError(Exception):
	""" Base class that raises a garden error """
	def __init__(self, message="A garden error occurred!"):
		super().__init__(message)

class PlantError(GardenError):
	""" Inherits from GardenError and raises PlantError """
	def __init__(self, message="The tomato plant is vilting!"):
		super().__init__(message)

class WaterError(GardenError):
	""" Inherits from GardenError and raises WaterError """
	def __init__(self, message="Not enough water in the tank!"):
		super().__init__(message)

def test_custom_errors():
	""" Test customized errors """

	print("Testing PlantError...")
	try:
		raise PlantError()
	except PlantError as e:
		print(f"Caught PlantError: {e}")
	print()
	print("Testing WaterError...")
	try:
		raise WaterError()
	except WaterError as e:
		print(f"Caught WaterError: {e}")
	print()
	print("Testing catching all garden errors...")
	errors = [PlantError(), WaterError()]
	for err in errors:
		try:
			raise err
		except GardenError as e:
			print(f"Caught a garden error: {e}")
	print()
	print("All custom error types work correctly!")

if __name__ == "__main__":
	test_custom_errors()