import numpy as np

def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Sol 1: numpy
    #return scalar * np.array(matrix)

    # Sol 2: manual
    out = []

    for row in matrix:
        out.append([scalar*elem for elem in row])

    return out