import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    row=len(A)
    col=len(A[0])
    trans=np.zeros((col,row))
    for i in range(row):
        for j in range(col):
            trans[j][i]=A[i][j]
    return trans