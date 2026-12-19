def get_number(prompt):
    """یک عدد از کاربر بگیرد و تا وقتی معتبر نبود دوباره بپرسد."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number!")


def calculator():
    num_1 = get_number("Please enter your first number: ")
    num_2 = get_number("Please enter your second number: ")

    # محاسباتی که به صفر بودن num_2 حساس نیستند
    print(f"Addition is {num_1 + num_2}")
    print(f"Subtraction is {num_1 - num_2}")
    print(f"Multiplication is {num_1 * num_2}")
    print(f"Exponent is {num_1 ** num_2}")

    # محاسباتی که به صفر بودن num_2 حساس هستند
    try:
        print(f"Division is {num_1 / num_2}")
        print(f"Remainder is {num_1 % num_2}")
    except ZeroDivisionError:
        print("Cannot divide by zero!")
        print("Cannot calculate remainder with zero!")


calculator()





# without Error management -------------------------------------------------------------------------------

# num_1 = float(input('plz enter ur first number: '))
# num_2 = float(input('plz enter ur second number: '))

# # محاسباتی که به صفر بودن num_2 حساس نیستند
# sum_result = num_1 + num_2
# sub_result = num_1 - num_2
# mult_result = num_1 * num_2
# pow_result = num_1 ** num_2

# # محاسباتی که به صفر بودن num_2 حساس هستند
# if num_2 == 0:
#     print("Cannot divide by zero!")
#     print("Cannot calculate remainder with zero!")
# else:
#     div_result = num_1 / num_2
#     rem_result = num_1 % num_2
#     print(f"Division is {div_result}")
#     print(f"Remainder is {rem_result}")



# print(f"Addition is {sum_result}")
# print(f"subtraction is {sub_result}")
# print(f"multiplication is {mult_result}")
# print(f"exponent is {pow_result}")