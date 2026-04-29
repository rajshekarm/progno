from fastapi import FastAPI
from app.services.inference import run_inference

app = FastAPI()

@app.post("/predict")
def predict(data: dict):
    return run_inference(data)