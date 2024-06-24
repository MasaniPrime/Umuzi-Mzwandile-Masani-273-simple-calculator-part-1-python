import pytest
from simple_calculator import calculator


def test_add_null_input():
    with pytest.raises(ValueError, match="Please enter at least one integer"):
        calculator.add()


def test_multiply_null_input():
    with pytest.raises(ValueError, match="Please enter at least one integer"):
        calculator.multiply()


@pytest.mark.parametrize(
    ("input_numbers", "expected"),
    (
        ((2,), 2),
        ((0, 3, 6, -8, 1, 1), 3),
        ((-1, -1), -2),
        ((-2, -7), -9),
        ((6, -3), 3),
    ),
)
def test_add(input_numbers, expected):
    assert calculator.add(*input_numbers) == expected


@pytest.mark.parametrize(
    ("input_number1", "expected"),
    (
        ((2, -3, -5), 30),
        ((1, 1, 1, 1, 1), 1),
        ((-1, -1), 1),
        ((0, 0, 0 - 2, 0, -7), 0),
        ((6,), 6),
    ),
)
def test_multiply(input_number1, expected):
    assert calculator.multiply(*input_number1) == expected


@pytest.mark.parametrize(
    ("inputs"),
    (
        ("string", "3", 6),
        (1, "1", 1),
        (-1, -1, 1, "iyfuijy"),
        ([-2, -7, 14]),
        (6.3),
        "thgdfjh",
    ),
)
def test_add_invalid_input(inputs):
    with pytest.raises(ValueError, match="Please enter integers only"):
        calculator.add(inputs)


@pytest.mark.parametrize(
    ("inputs"),
    (
        ("string", "3", 6),
        (1, "1", 1),
        (-1, -1, 1, "iyfuijy"),
        ([-2, -7, 14]),
        (6.4, 99),
        "vgbjhknj",
    ),
)
def test_multiply_invalid_input(inputs):
    with pytest.raises(ValueError, match="Please enter integers only"):
        calculator.multiply(inputs)
