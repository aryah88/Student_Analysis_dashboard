# train_model.py
import os
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.cluster import KMeans
import joblib

os.makedirs("models", exist_ok=True)

np.random.seed(0)
N = 500
df = pd.DataFrame({
    "student_id": np.arange(N),
    "name": [f"Student_{i}" for i in range(N)],
    "class": np.random.choice(["A","B","C"], N),
    "comprehension": np.random.uniform(40, 100, N),
    "attention": np.random.uniform(30, 100, N),
    "focus": np.random.uniform(20, 100, N),
    "retention": np.random.uniform(10, 100, N),
    "engagement_time": np.random.uniform(5, 120, N),
})

df["assessment_score"] = (
    0.25*df["comprehension"] + 0.25*df["attention"] + 0.2*df["focus"] +
    0.2*df["retention"] + 0.05*(df["engagement_time"]/120*100) +
    np.random.normal(0, 6, N)
).clip(0, 100)

FEATURES = ["comprehension","attention","focus","retention","engagement_time"]
X = df[FEATURES]
y = df["assessment_score"]

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("rf", RandomForestRegressor(n_estimators=200, random_state=0))
])
pipeline.fit(X, y)

# Fit kmeans on scaled features
X_scaled = pipeline.named_steps["scaler"].transform(X)
kmeans = KMeans(n_clusters=3, random_state=0).fit(X_scaled)

df["predicted_score"] = pipeline.predict(X).round(2)
df["persona"] = kmeans.labels_

joblib.dump(pipeline, "models/pipeline.joblib")
joblib.dump(kmeans, "models/kmeans.joblib")
df.to_csv("models/sample_train.csv", index=False)

print("Saved pipeline and kmeans into backend/models/")
