def addition(number_1, number_2):
	return number_1 + number_2

def subtraction(number_1, number_2):
	return number_1 - number_2

def multiplication(number_1, number_2):
	return number_1 * number_2

def division(number_1, number_2):
	return number_1 / number_2

def modulus(number_1, number_2):
	return number_1 % number_2

def floor_division(number_1, number_2):
	return number_1 // number_2

def power(number_1, number_2):
	return number_1 ** number_2

def show_available_options():
	print("Available Operations:\n")
	print("1. Addition\n")
	print("2. Subtraction\n")
	print("3. Multiplication\n")
	print("4. Division\n")
	print("5. Modulus\n")
	print("6. Floor Division\n")
	print("7. Power\n")
	print("8. Exit\n")

print("-"*30+"\n")
print("Welcome to Simple Calculator\n")
print("-"*30+"\n")
show_available_options()

calculator_condition = True

while calculator_condition:
	print("\n")

	user_operation = int(input("Enter your option: "))

	if user_operation in range(1, 8):
		try:
			number_1 = int(input(" Enter number 1 "))
			number_2 = int(input(" Enter number 2 "))
		except ValueError:
			print("Invalid input. Please enter numeric values.")
			continue

		if user_operation == 1:
			result = addition(number_1, number_2)
			print(f"The result of  {number_1} + {number_2} is {result}")
			
		elif user_operation == 2:
			result = subtraction(number_1, number_2)
			print(f"The result of  {number_1} - {number_2} is {result}")
			
		elif user_operation == 3:
			result = multiplication(number_1, number_2)
			print(f"The result of  {number_1} x {number_2} is {result}")
			
		elif user_operation == 4:
			# Division
			if number_2 != 0:
				result = division(number_1, number_2)
				print(f"The result of  {number_1} / {number_2} is {result}")
			else:
				print("Error: Division by zero is not allowed.")
		
		elif user_operation == 5:
			if number_2 != 0:
				result = modulus(number_1, number_2)
				print(f"The result of  {number_1} % {number_2} is {result}")
			else:
				print("Error: Modulus by zero is not allowed.")

		elif user_operation == 6:
			result = floor_division(number_1, number_2)
			print(f"The result of  {number_1} // {number_2} is {result}")

		elif user_operation == 7:
			result = power(number_1, number_2)
			print(f"The result of  {number_1} ^ {number_2} is {result}")

	elif user_operation == 8:
		print("Thanks for using calculator ! See you again.")
		calculator_condition = False

	else:
		print("\nInvalid Options. Please select a valid option from below.\n")
		show_available_options()