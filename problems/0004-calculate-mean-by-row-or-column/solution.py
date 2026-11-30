import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix = np.asarray(matrix)
    if mode == "column":
        matrix = matrix.T
    elif mode != "row":
        raise ValueError
    means = [np.mean(i) for i in matrix]
    return means