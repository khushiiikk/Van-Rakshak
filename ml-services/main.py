from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

# Import our ML models
from tree_counter import TreeCounter
from risk_sentinel import RiskSentinel
from payout_engine import PayoutEngine
import utils_gis

import mlflow
import mlflow.pyfunc

app = FastAPI(title="Van-Rakshak ML API")

# Initialize models
tc = TreeCounter()
rs = RiskSentinel()
pe = PayoutEngine()

# Configure MLflow
mlflow.set_tracking_uri("http://mlflow:5000")
mlflow.set_experiment("Van-Rakshak_Inference")

class RegionBounds(BaseModel):
    min_lat: float
    min_lon: float
    max_lat: float
    max_lon: float

class TreePrediction(BaseModel):
    count: int
    boxes: List[dict]

class AnomalyResult(BaseModel):
    is_anomaly: bool
    score: float
    coord: str

@app.get("/")
def read_root():
    return {"message": "Van-Rakshak ML API is running"}

@app.post("/predict/trees", response_model=TreePrediction)
async def predict_trees(image_path: str):
    try:
        with mlflow.start_run(run_name="tree_prediction"):
            boxes = tc.predict_image(image_path)
            mlflow.log_param("image_path", image_path)
            mlflow.log_metric("crown_count", len(boxes))
            return {"count": len(boxes), "boxes": boxes.to_dict('records')}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/detect/risk")
async def detect_risk(region: RegionBounds):
    # Mock data ingestion and detection
    from data_ingestion import fetch_thermal_data
    data = fetch_thermal_data((region.min_lat, region.min_lon, region.max_lat, region.max_lon))
    
    # Simple logic to test risk
    thermal_values = np.array([[d[2]] for d in data])
    results = rs.detect_anomalies(thermal_values)
    
    anomalies = []
    for i, res in enumerate(results):
        if res == -1:
            anomalies.append({
                "lat": data[i][0],
                "lon": data[i][1],
                "temp": data[i][2]
            })
            
    if len(anomalies) > 0:
        rs.trigger_sos([f"{a['lat']},{a['lon']}" for a in anomalies])
        
    return {"anomalies_found": len(anomalies), "details": anomalies}

@app.post("/calculate/payouts")
async def calculate_payouts(community_data: List[dict]):
    payouts = pe.calculate_payouts(community_data)
    pe.generate_audit_log(payouts, "payout_audit.json")
    return payouts

if __name__ == "__main__":
    import numpy as np # Added for thermal_values
    uvicorn.run(app, host="0.0.0.0", port=8001)
