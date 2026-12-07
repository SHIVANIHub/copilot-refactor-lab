import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([3, 1, 4, 1, 5, 9], [1, 1, 3, 4, 5, 9]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([], []),
        ([5], [5]),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_does_not_modify_original():
    numbers = [3, 2, 1]

    result = bubble_sort(numbers)

    assert result == [1, 2, 3]
    assert numbers == [3, 2, 1]


def test_bubble_sort_accepts_iterable():
    assert bubble_sort((3, 1, 2)) == [1, 2, 3]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([-2, 0, 3], 13),
        ((1, 2, 3), 14),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
