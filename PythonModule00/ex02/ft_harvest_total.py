def ft_harvest_total():
	"""
		Asks for weigth of harvest for 3 days, calculates the total and print it.
	"""

	total = 0
	for i in range(3):
		total += int(input(f"Day {i + 1} harvest: "))
	print(f"Total harvest: {total}")
