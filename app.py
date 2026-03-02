def multiply_two_numbers():
    print("=" * 40)
    print("     Number Multiplier")
    print("=" * 40)

    cuanum1 = float(input("Enter first number: "))
    cuanum2 = float(input("Enter second number: "))

    result = cuanum1 * cuanum2

    print(f"\n{cuanum1} × {cuanum2} = {result}")

multiply_two_numbers()