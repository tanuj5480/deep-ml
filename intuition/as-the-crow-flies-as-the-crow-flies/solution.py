def distance(a, b):
    import numpy as np
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    if len(a) < 3:
        return np.sqrt( (a[0] - b[0])**2 + (a[1] - b[1])**2)
    else:
        return np.sqrt( (a[0] - b[0])**2 + (a[1] - b[1])**2 + (a[2] - b[2])**2)

