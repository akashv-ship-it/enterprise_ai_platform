from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


class CustomerSegmentation:

    def train(self, X, max_clusters=6):

        results = {}

        for k in range(2, max_clusters + 1):

            model = KMeans(
                n_clusters=k,
                random_state=42,
                n_init=10
            )

            labels = model.fit_predict(X)

            results[k] = {
                "inertia": model.inertia_,
                "silhouette_score": silhouette_score(X, labels),
                "model": model
            }

        return results