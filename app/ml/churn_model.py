import xgboost as xgb
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)


class ChurnPrediction:

    def train(self, X_train, X_test, y_train, y_test, preprocessor):

        models = {
            "Logistic Regression": LogisticRegression(max_iter=1000),
            "Decision Tree": DecisionTreeClassifier(random_state=42),
            "Random Forest": RandomForestClassifier(
                n_estimators=100,
                random_state=42
            ),
            "XGBoost": xgb.XGBClassifier(
                n_estimators=100,
                max_depth=3,
                learning_rate=0.1,
                eval_metric="logloss",
                random_state=42
            )
        }

        results = {}

        for name, model in models.items():

            pipeline = Pipeline([
                ("preprocessor", preprocessor),
                ("model", model)
            ])

            pipeline.fit(X_train, y_train)

            predictions = pipeline.predict(X_test)
            probabilities = pipeline.predict_proba(X_test)[:, 1]

            results[name] = {
                "F1 Score": f1_score(
                    y_test, predictions, zero_division=0
                ),
                "ROC AUC": roc_auc_score(
                    y_test, probabilities
                ),
                "Confusion Matrix": confusion_matrix(
                    y_test, predictions
                ).tolist(),
                "Report": classification_report(
                    y_test, predictions, zero_division=0
                ),
                "model": pipeline
            }

        return results