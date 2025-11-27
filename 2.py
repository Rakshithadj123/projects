def is_prime(number):
    """
    Checks if a given number is a prime number.

    Args:
        number: An integer.

    Returns:
        True if the number is prime, False otherwise.
    """
    if number <= 1:
        return False  # Numbers less than or equal to 1 are not prime

    # Check for divisibility from 2 up to the square root of the number
    # We only need to check up to the square root because if a number 'n' has a factor 'f' greater than its square root,
    # then it must also have a factor 'n/f' which is less than its square root.
    for i in range(2, int(number**0.5) + 1):
        if number % i == 0:
            return False  # If divisible, it's not prime
    return True  # If no divisors found, it's prime

# Example usage:
user_input = input("Enter a number to check for primality: ")
num = int(user_input)

if is_prime(num):
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")