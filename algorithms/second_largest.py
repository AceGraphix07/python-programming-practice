def find_second_largest(numbers):
    if not numbers:
        return None, None

    largest = numbers[0]
    second_largest = None

    for number in numbers[1:]:
        if number > largest:
            second_largest = largest
            largest = number

        elif number < largest:
            if second_largest is None or number > second_largest:
                second_largest = number

    return largest, second_largest


# Testing
numbers = [5, 20, 12, 8]

largest, second_largest = find_second_largest(numbers)

if largest is None:
    print("List is empty")
else:
    print(f"Largest: {largest}")

    if second_largest is None:
        print("No second-largest distinct number")
    else:
        print(f"Second largest: {second_largest}")