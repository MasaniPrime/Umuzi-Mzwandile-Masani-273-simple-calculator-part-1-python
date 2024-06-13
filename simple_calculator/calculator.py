def input_checker(*inputs):

    if len(inputs) == 0:
        raise ValueError("Please enter at least one integer")
    
    for number in inputs:
        if not isinstance(number, int):
            raise ValueError("Please enter integers only")


def add(*inputs):

    input_checker(*inputs)
    sum_result = 0

    for number in inputs:
        sum_result += number

    return sum_result


def multiply(*inputs):
    input_checker(*inputs)
    product_result = 1

    for number in inputs:
        product_result *= number

    return product_result
