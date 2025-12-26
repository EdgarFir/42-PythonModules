def check_temperature(temp_str: str) -> int:
	"""
		Convert temp_str to integer, validate temperature and display message.
		Return:
			-1 if temp_str is not a valid number
			-1 if temp_str < 0 or > 40
			temp_str converted to int if valid temperature

		:param temp_str: string received by user
		:type temp_str: str
	"""

	print(f"Testing temperature: {temp_str}")
	try:
		temp = int(temp_str)
	except ValueError:
		print(f"Error: {temp_str} is not a valid number")
		return -1
	if temp < 0:
		print(f"Error: {temp} is too cold for plants (min 0°C)")
		return -1
	if temp > 40:
		print(f"Error: {temp} is too hot for plants (max 40°C)")
		return -1
	print(f"Temperature {temp}°C is perfect for plants!")
	return temp

def test_temperature_input() -> None:
	"""
		Test check_temperature with different "temperatures".
	"""
	check_temperature("25")
	print()
	check_temperature("abc")
	print()
	check_temperature("100")
	print()
	check_temperature("-50")

	print()
	print("All tests completed - program didn't crash!")

if __name__ == "__main__":
	test_temperature_input()