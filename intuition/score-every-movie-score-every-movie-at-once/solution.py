import numpy as np

def scores(movies, taste):
    np.array(movies)
    np.array(taste)
    res = np.array([])

    for movie in movies:
        res = np.append(res, np.dot(movie, taste))

    return res
