import pandas as pd
import joblib

from sklearn.preprocessing import StandardScaler
from app.ml.clustering import CustomerSegmentation

# Load customer data
data = pd.read_csv("data/raw/customers.csv")

# Select numerical features
X = data[[
    "age",
    "tenure",
    "monthly_charges",
    "total_charges"
]]

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train clustering models
trainer = CustomerSegmentation()
results = trainer.train(X_scaled)

# Select best cluster
best_k = max(
    results,
    key=lambda k: results[k]["silhouette_score"]
)

best_model = results[best_k]["model"]

# Save model and scaler
joblib.dump(
    {
        "scaler": scaler,
        "model": best_model,
        "features": list(X.columns)
    },
    "models/customer_segmentation.pkl"
)

print("Best Clusters:", best_k)
print("Silhouette Score:", results[best_k]["silhouette_score"])
print("Customer Segmentation Model Saved Successfully!")