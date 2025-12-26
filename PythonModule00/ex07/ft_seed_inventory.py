def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
	"""

	Receive seed type, his quantity and unit measure and display differente information
	based on unit.
	If unit different from packets, grams or area, display an error.

	:param seed_type: seed type
	:type seed_type: str
	:param quantity: seed quantity
	:type quantity: int
	:param unit: measure in units
	:type unit: str

	Returns:
		None

	"""


	if unit not in ["packets", "grams", "area"]:
		print("Unknown unit type")
		return None
	message = f"{seed_type.capitalize()} seeds: "
	if unit == "packets":
		message += f"{quantity} packets available"
	elif unit == "grams":
		message += f"{quantity} grams total"
	else:
		message += f"covers {quantity} square meters"
	print(message)
