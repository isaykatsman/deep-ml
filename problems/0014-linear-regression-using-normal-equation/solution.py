import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # X : N x d, y: N x 1
    # We'll use the solution to normal equation, (X^T X)^{-1} X^T y
    # (X^T X)^{-1} : d x d
    # X^T: d x N
    # y: N x 1
    # So: (d x d) (d x N) (N x 1) = (d x 1), which is a correct shape for beta
    
    Xarr = np.array(X)
    yarr = np.array(y)

    return np.linalg.inv(Xarr.T @ Xarr) @ Xarr.T @ y