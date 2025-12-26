class NonePlantError(Exception):
	def __init__(self, message="Cannot water None - invalid plant!"):
		super().__init__(message)

def water_plants(plant_list: list) -> None:
	print("Opening watering system")
	try:
		for plant in plant_list:
			if not plant:
				raise NonePlantError()
			print(f"Watering {plant}")
	except NonePlantError as e:
		print(f"Error: {e}")
	finally:
		print("Closing watering system (cleanup)")

if __name__ == "__main__":
	print("=== Garden Watering System ===")
	print("Testing normal watering")
	water_plants(["tomato", "lettuce", "carrots"])
	print()
	print("Testing with error...")
	water_plants(["tomato", None, "lettuce", "carrots"])
	print()
	print("Cleanup always happens, even with errors!")
