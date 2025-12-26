def garden_operations():
	# ValueError
	a = int("abc")
	# ZeroDivisionError
	10 / 0
	# FileNotFoundError
	open("notfound.txt")
	# KeyError
	test = {"key": "val"}
	key = test["k"]

def test_error_types():
	""" Test and handle error types: 
			ValueError,
			ZeroDivisonError,
			FileNotFoundError,
			KeyError
	"""

	try:
		a = int("abc")
	except ValueError:
		print("Testing ValueError...")
		print("Caught ValueError: invalid literal for int()")
		print()
	try:
		10 / 0
	except ZeroDivisionError:
		print("Testing ZeroDivisonError...")
		print("Caught ZeroDivisionError: division by zero")
		print()
	try:
		open("missing.txt")
	except FileNotFoundError:
		print("Testing FileNotFoundError...")
		print("Caught FileNotFoundError: No such file 'missing.txt'")
		print()
	try:
		plants = {"plant": 1}
		plant = plants["_plant"]
	except KeyError:
		print("Testing KeyError...")
		print("Caught KeyError: 'missing\_plant")
		print()
	try:
		a = int("abc")
		10 / 0
		open("missing.txt")
		plants = {"plant": 1}
		plant = plants["_plant"]
	except(ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
		print("Testing multiple errors together...")
		print("Caught an error, but program continues!")

	print()
	print("All error types tested successfully!")

if __name__ == "__main__":
	print("=== Garden Error Types Demo ===\n")
	test_error_types()