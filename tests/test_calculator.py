import pytest

from simple_calculator import calculator


@pytest.mark.parametrize(
	('input_number1', 'input_number2', 'output_number'),
	(
		(2, 3, 5),
		(1, 1, 2),
		(-1, -1, -2),
		(-2, -7, -9),
		(6, -3, 3)
	)

)


def test_add(input_number1, input_number2, output_number):
    assert calculator.add(input_number1,input_number2) == output_number


@pytest.mark.parametrize(
	('input_number1', 'input_number2', 'output_number'),
	(
		(2, 3, 6),
		(1, 1, 1),
		(-1, -1, 1),
		(-2, -7, 14),
		(6, -3, -18)
	)

)


def test_multiply(input_number1, input_number2, output_number):
    assert calculator.multiply(input_number1, input_number2) == output_number
