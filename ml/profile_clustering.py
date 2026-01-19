import numpy as np
from sklearn.cluster import KMeans

def cluster_profiles(data):
    if len(data) < 2:
        return None
    X = np.array(data).reshape(-1, 1)
    kmeans = KMeans(n_clusters=2, n_init=10)
    kmeans.fit(X)
    return kmeans.labels_.tolist()