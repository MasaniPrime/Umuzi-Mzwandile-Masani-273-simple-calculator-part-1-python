import pytest
from simple_calculator import calculator


@pytest.mark.parametrize("function", [calculator.add, calculator.multiply])
def test_null_input(function):
    with pytest.raises(ValueError, match="Please enter at least one integer"):
        function()


@pytest.mark.parametrize(
    ("input_numbers", "expected"),
    [
        ((2,), 2),
        ((0, 3, 6, -8, 1, 1), 3),
        ((-1, -1), -2),
        ((-2, -7), -9),
        ((6, -3), 3),
    ],
)
def test_add(input_numbers, expected):
    assert calculator.add(*input_numbers) == expected


@pytest.mark.parametrize(
    ("input_numbers", "expected"),
    [
        ((2, -3, -5), 30),
        ((1, 1, 1, 1, 1), 1),
        ((-1, -1), 1),
        ((0, 0, 0 - 2, 0, -7), 0),
        ((6,), 6),
    ],
)
def test_multiply(input_numbers, expected):
    assert calculator.multiply(*input_numbers) == expected


@pytest.mark.parametrize(
    ("function", "inputs"),
    [
        (calculator.add, ("string", "3", "6.7")),
        (calculator.add, (1.3, 0.0019, 3664.00)),
        (calculator.add, ({-1: "1", 1: "iyfuijy"}, {"w": 3})),
        (calculator.add, ([-2, -7, 14], [], ["uu", "7"])),
        (calculator.add, ({"thgdfjh", ""}, {3, 5, 2, 5}, {2, 4})),
        (calculator.multiply, ("string", "3", "6")),
        (calculator.multiply, (1.3, 0.0019, 3664.00)),
        (calculator.multiply, ({-1: "1", 1: "iyfuijy"}, {"w": 3})),
        (calculator.multiply, ([-2, -7, 14], [], ["uu", "7"])),
        (calculator.multiply, ({"thgdfjh"}, {3, 5, 2, 5}, {2, 4})),
    ],
)
def test_invalid_inputs(function, inputs):
    with pytest.raises(ValueError, match="Please enter integers only"):
        function(*inputs)
