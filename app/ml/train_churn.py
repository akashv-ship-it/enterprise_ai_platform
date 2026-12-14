import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from app.ml.preprocessing import create_preprocessor
from app.ml.churn_model import ChurnPrediction

# Load dataset
df = pd.read_csv("data/raw/customers.csv")

# Separate features and target
X = df.drop("churn", axis=1)
y = df["churn"]

# Column types
numerical_columns = [
    "age",
    "tenure",
    "monthly_charges",
    "total_charges"
]

categorical_columns = ["contract"]

# Preprocessing
preprocessor = create_preprocessor(
    numerical_columns,
    categorical_columns
)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y
)

# Train models
trainer = ChurnPrediction()

results = trainer.train(
    X_train,
    X_test,
    y_train,
    y_test,
    preprocessor
)

# Select best model
best_model_name = max(
    results,
    key=lambda name: results[name]["F1 Score"]
)

best_model = results[best_model_name]["model"]

# Save model
joblib.dump(best_model, "models/churn_model.pkl")

print("Best Model:", best_model_name)
print("F1 Score:", results[best_model_name]["F1 Score"])
print("Churn Model Saved Successfully!")