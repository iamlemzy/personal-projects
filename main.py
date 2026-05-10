# i want to create a function that adds two numbers and divides the answer by 2
def add_div(a, b):
    """
    This function adds two numbers and divides the answer by 2
    """""
    return float (a + b)/2

num1 = float(input("Enter first Number: "))
num2 = float(input("Enter Second Number: "))
print(f" The sum of {num1} and {num2} divide by 2 is {add_div(num1, num2)}") 