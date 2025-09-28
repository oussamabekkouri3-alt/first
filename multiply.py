def multiply_five(a, b, c, d, e):
    """Return the product of five numbers.

    Args:
        a, b, c, d, e: Numbers (int or float).

    Returns:
        The product (int or float).

    Raises:
        TypeError: if any argument is not an int or float.
    """
    nums = (a, b, c, d, e)
    product = 1
    for i, n in enumerate(nums, 1):
        if not isinstance(n, (int, float)):
            raise TypeError(f"Argument {i} is not a number: {n!r}")
        product *= n
    return product


if __name__ == "__main__":
    # Quick demo when run directly
    examples = [
        (5, 2, 5, 4, 5),
        (1.5, 2, 0.5, 4, 1),
        (-1, 2, -3, 4, 1),
        (1, 0, 3, 4, 5),
    ]

    for args in examples:
        print(f"multiply_five{args} = {multiply_five(*args)}")
