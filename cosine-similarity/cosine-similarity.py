import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    pro=np.dot(a,b)
    x,y=0,0
    for i in range(len(a)):
        x=x+(a[i]*a[i])
        y=y+(b[i]*b[i])
    x=np.sqrt(x)
    y=np.sqrt(y)
    return pro/(x*y) if (x*y) != 0 else 0
        