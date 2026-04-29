# Cardiac Dispatch ML MVP

## Run API
pip install -r requirements.txt
uvicorn app.main:app --reload

## Endpoint
POST /predict

## Example Input
{
  "clinical_features": [65, 120, 80],
  "time_features": [10, 2, 1]
}