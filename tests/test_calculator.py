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
        ((6, -3), 3),
    ],
)
def test_add(input_numbers, expected):
    assert calculator.add(*input_numbers) == expected


@pytest.mark.parametrize(
    ("input_numbers", "expected"),
    [
        ((2, -3), -6),
        ((1, 1, 1, 1, 1), 1),
        ((0, -2, 0, -7), 0),
        ((6,), 6),
    ],
)
def test_multiply(input_numbers, expected):
    assert calculator.multiply(*input_numbers) == expected


@pytest.mark.parametrize(
    ("function", "inputs"),
    [
        (calculator.add, "3"),
        (calculator.add, 1.3),
        (calculator.add, {-1: 2, 1: 1}),
        (calculator.add, [-2, -7, 14]),
        (calculator.add, {3, 5, 2, 5}),
        (calculator.multiply, "3"),
        (calculator.multiply, 1.3),
        (calculator.multiply, {-1: 2, 1: 1}),
        (calculator.multiply, [-2, -7, 14]),
        (calculator.multiply, {3, 5, 2, 5}),
    ],
)
def test_invalid_inputs(function, inputs):
    with pytest.raises(ValueError, match="Please enter integers only"):
        function(inputs)
