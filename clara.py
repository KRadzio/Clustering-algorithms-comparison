import numpy as np

# dist
def total_cost(X, medoid_indices):

    medoids = X[medoid_indices]

    distances = np.linalg.norm(
        X[:, None] - medoids,
        axis=2
    )

    return np.sum(np.min(distances, axis=1))

# random start
def initialize_medoids(X, k):

    np.random.seed(42)
    return np.random.choice(
        len(X),
        k,
        replace=False
    )
       
# pam 
def pam(X, k, max_iter=50):

    medoids = initialize_medoids(X, k)

    current_cost = total_cost(X, medoids)

    for _ in range(max_iter):

        improved = False

        for medoid_pos in range(len(medoids)):

            for candidate in range(len(X)):

                if candidate in medoids:
                    continue

                new_medoids = medoids.copy()

                new_medoids[medoid_pos] = candidate

                new_cost = total_cost(
                    X,
                    new_medoids
                )

                if new_cost < current_cost:
                    medoids = new_medoids
                    current_cost = new_cost
                    improved = True
                    break

        if improved:
            break

    return medoids

# clara itself
def clara(
    X,
    k,
    sample_size=1000,
    n_samples=5
):

    best_medoids = None
    best_cost = np.inf

    for _ in range(n_samples):

        idx = np.random.choice(
            len(X),
            min(sample_size, len(X)),
            replace=False
        )

        sample = X[idx]

        sample_medoids_local = pam(
            sample,
            k
        )

        medoids_global = idx[
            sample_medoids_local
        ]

        cost = total_cost(
            X,
            medoids_global
        )

        if cost < best_cost:

            best_cost = cost
            best_medoids = medoids_global

    return best_medoids

# clusters at the end
def predict_clusters(
    X,
    medoid_indices
):

    medoids = X[medoid_indices]

    distances = np.linalg.norm(
        X[:, None] - medoids,
        axis=2
    )

    return np.argmin(
        distances,
        axis=1
    )