from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


class RevenuePrediction:

    def train(self, X_train, X_test, y_train, y_test, preprocessor):

        models = {
            "Linear Regression": LinearRegression(),
            "Ridge Regression": Ridge(),
            "Lasso Regression": Lasso()
        }

        results = {}

        for name, model in models.items():

            pipeline = Pipeline([
                ("preprocessor", preprocessor),
                ("model", model)
            ])

            pipeline.fit(X_train, y_train)

            predictions = pipeline.predict(X_test)

            results[name] = {
                "MAE": mean_absolute_error(y_test, predictions),
                "MSE": mean_squared_error(y_test, predictions),
                "R2": r2_score(y_test, predictions),
                "model": pipeline
            }

        return results