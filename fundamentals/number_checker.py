while True:
    try:
        number = int(input("Enter the number: "))

        # Determine sign
        if number == 0:
            print("zero")
        elif number < 0:
            print("negative")
        else:
            print("positive")

        # Determine parity
        if number % 2 == 0:
            print("even")
        else:
            print("odd")

        break

    except ValueError:
        print("Please enter a valid integer.")