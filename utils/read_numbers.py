import math

def safe_read_float(prompt: str, minimum: float = None, maximum: float = None) -> float:
	"""This function reads float numbers in a safe manner (accounting for the 5 scenarios that cause number-reading to fail).

	Args:
		prompt (str): input prompt presented to the user to indicate what they should enter
		minimum (float, optional): Minimum value for validation in business rules where a limit is stipulated. Defaults to None.
		maximum (float, optional): Maximum value for validation in business rules where a limit is stipulated. Defaults to None.

	Returns:
		float: Value entered by the user after passing all validations
	"""

	while True:
		entry_value = input(prompt).strip()
		try:
			value = float(entry_value)
		except ValueError:
			# Handles empty and invalid strings
			print("Invalid Value. Enter a valid value!")
			continue

		# Handles "nan, inf e -inf"
		if not math.isfinite(value):
			print("Error: Infinite or invalid (NaN) values ​​are not allowed!")
			continue

		# Business rule: Captures values ​​outside the permitted range
		if minimum is not None and value < minimum:
			print(f"Error: The value must be greater than or equal to {minimum}!")
			continue
		if maximum is not None and value > maximum:
			print(f"Error: The value must be less than or equal to {maximum}!")
			continue

		return value

if __name__ == "__main__":
    n1 = safe_read_float("Enter a value: ")
    while True:
        n2 = safe_read_float("Enter other value: ")
        if n2 != 0:
            break
        print("Error: Division by zero is not allowed!")
    print(f"The division result is: {n1 / n2}")

