"""Utility functions for sorting and numerical calculations."""


def bubble_sort(numbers):
    """Return a sorted copy of an iterable using bubble sort.

    The original iterable is not modified.

    Args:
        numbers: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    sorted_numbers = list(numbers)

    for i in range(len(sorted_numbers) - 1):
        swapped = False
        for j in range(len(sorted_numbers) - i - 1):
            if sorted_numbers[j] > sorted_numbers[j + 1]:
                sorted_numbers[j], sorted_numbers[j + 1] = (
                    sorted_numbers[j + 1],
                    sorted_numbers[j],
                )
                swapped = True

        if not swapped:
            break

    return sorted_numbers


def sum_of_squares(numbers):
    """Return the sum of squares of the numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.
    """
    return sum(map(lambda number: number**2, numbers))