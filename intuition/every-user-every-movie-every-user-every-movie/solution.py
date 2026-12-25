import numpy as np

def all_scores(movies, tastes):
    rows = []

    for movie in movies:

        row = np.array([])

        for i in range(tastes.shape[1]):

            row = np.append(row, np.dot(movie, tastes[:,i]))

        rows.append(row)

    return np.vstack(rows)