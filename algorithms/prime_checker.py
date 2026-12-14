def is_prime(n):
    # Numbers less than or equal to 1 are not prime
    if n <= 1:
        return False

    # Check possible divisors up to the square root
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


# Testing
print(is_prime(2))
print(is_prime(7))
print(is_prime(9))
print(is_prime(100))
print(is_prime(97))