def input_checker(*inputs):

    for number in inputs:
        if not isinstance(number, int):
            raise ValueError("Please enter integers only")


def add(*inputs):

    input_checker(*inputs)
    total = 0

    for number in inputs:
        total += number

    return total


def multiply(*inputs):
    input_checker(*inputs)
    total = 1

    for number in inputs:
        total *= number

    return total
