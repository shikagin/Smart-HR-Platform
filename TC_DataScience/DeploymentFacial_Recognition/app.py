from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from predictor import FaceRecognitionPredictor
from PIL import Image
import numpy as np
import io
import os

# Initialize the FastAPI app
app = FastAPI()

# Load the saved model
MODEL_PATH = "model.pkl"
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model file not found at {MODEL_PATH}")

predictor = FaceRecognitionPredictor(MODEL_PATH)

@app.post("/predict/")
async def predict(image: UploadFile = File(...)):
    """
    Endpoint to predict from an uploaded image.
    Returns:
        - prediction (str): Predicted label.
        - confidence (float): Prediction confidence.
    """
    # Check if the uploaded file is an image
    if image.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="File must be a valid image (JPEG or PNG)")
    
    # Read the image data
    try:
        image_data = await image.read()
        img = Image.open(io.BytesIO(image_data)).convert("RGB")
        
        # Save to temporary path for predictor
        temp_image_path = "temp_image.jpg"
        img.save(temp_image_path)
        
        # Perform prediction
        prediction, confidence = predictor.predict_single_image(temp_image_path)
        
        # Clean up the temporary image file
        os.remove(temp_image_path)
        
        # Return the result
        return JSONResponse(content={
            "prediction": prediction,
            "confidence": confidence
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

