import numpy as np

def scale(values):
    x = np.asarray(values, dtype=float)
    span, std = x.max()-x.min(), x.std()
    normalized = (x-x.min())/span if span else np.zeros_like(x)
    standardized = (x-x.mean())/std if std else np.zeros_like(x)
    return normalized, standardized

if __name__ == "__main__":
    a, b = scale([10, 20, 30, 40, 50])
    print("Min-max:", a)
    print("Standardized:", b)
