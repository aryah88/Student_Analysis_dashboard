# predict_service.py
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import joblib
from io import BytesIO
import os

app = FastAPI()

# allow dev origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# load artifacts
MODEL_PATH = os.path.join("models", "pipeline.joblib")
KMEANS_PATH = os.path.join("models", "kmeans.joblib")
pipeline = joblib.load(MODEL_PATH)
kmeans = joblib.load(KMEANS_PATH)

EXPECTED = ["comprehension","attention","focus","retention","engagement_time"]

@app.post("/predict")
async def predict_csv(file: UploadFile = File(...)):
    content = await file.read()
    try:
        df = pd.read_csv(BytesIO(content))
    except Exception as e:
        return {"error": f"Could not parse CSV: {e}"}

    # map columns case-insensitively
    cols = {c.lower(): c for c in df.columns}
    missing = [c for c in EXPECTED if c not in cols]
    if missing:
        return {"error": f"Missing columns: {missing}. Provide columns: {EXPECTED}"}

    X = df[[cols[c] for c in EXPECTED]].astype(float)
    preds = pipeline.predict(X).round(2)

    # get scaled data for kmeans
    try:
        scaler = pipeline.named_steps["scaler"]
        X_scaled = scaler.transform(X)
    except Exception:
        X_scaled = X.values

    personas = kmeans.predict(X_scaled)

    out = df.copy()
    out["predicted_score"] = preds
    out["persona"] = personas

    # return length and preview
    return {"n": len(out), "preview": out.head(200).to_dict(orient="records")}
# add near other imports in predict_service.py
from fastapi.responses import JSONResponse
import pandas as pd
import os

# ... your existing code ...

@app.get("/predict-sample")
def predict_sample():
    path = os.path.join("models", "sample_train.csv")
    if not os.path.exists(path):
        return JSONResponse({"error": "sample_train.csv not found on server. Run train_model.py"}, status_code=404)
    df = pd.read_csv(path)
    # ensure numeric fields are serializable plain python types
    return {"n": len(df), "preview": df.head(1000).to_dict(orient="records")}
