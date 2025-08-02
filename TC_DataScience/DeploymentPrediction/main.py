from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load the pre-downloaded model
model = joblib.load("random_forest_model.pkl")  

# Create FastAPI instance
app = FastAPI()

# Define input data structure
class PredictionInput(BaseModel):
    features: list[float]

# Define the prediction endpoint
@app.post("/predict/")
async def predict(input_data: PredictionInput):
    # Convert input features to numpy array
    features = np.array(input_data.features).reshape(1, -1)
    
    # Make prediction
    prediction = model.predict(features)
    
    # Return prediction
    return {"prediction": prediction.tolist()}
