from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import numpy as np
from PIL import Image
import torch
import io

from ml_models.brain_tumor import BrainTumorModel
from ml_models.pneumonia import PneumoniaModel
from ml_models.patient_outcomes import PatientOutcomeModel

app = FastAPI(
    title="Healthcare Analytics API",
    description="API for medical image analysis and patient outcome prediction",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with actual frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load models
brain_tumor_model = BrainTumorModel()
pneumonia_model = PneumoniaModel()
patient_outcome_model = PatientOutcomeModel()

@app.post("/api/analyze/brain-mri")
async def analyze_brain_mri(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        result = brain_tumor_model.predict(image)
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )

@app.post("/api/analyze/chest-xray")
async def analyze_chest_xray(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        result = pneumonia_model.predict(image)
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )

@app.post("/api/predict/patient-outcome")
async def predict_patient_outcome(patient_data: dict):
    try:
        result = patient_outcome_model.predict(patient_data)
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)