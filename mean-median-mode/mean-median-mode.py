from collections import Counter
import numpy as np
import statistics

def mean_median_mode(x: list) -> dict:
    mean=np.mean(x)
    median=np.median(x)
    mode = statistics.mode(x)
    dict={
        "mean":float(mean),
        "median":float(median),
        "mode":float(mode)
    }
    return dict
    