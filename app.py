"""
app.py
API FastAPI che carica il modello Iris e risponde con la classe prevista.
"""

from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib

app = FastAPI(title="Iris Classifier API")

# Carica il modello una sola volta, all'avvio dell'app
model = joblib.load("model.joblib")

# Nomi delle classi del dataset Iris (nello stesso ordine usato da sklearn)
CLASS_NAMES = ["setosa", "versicolor", "virginica"]


class IrisFeatures(BaseModel):
    """Body della richiesta POST /predict: 4 misure in centimetri."""
    features: list[float] = Field(
        ...,
        min_length=4,
        max_length=4,
        description="sepal_length, sepal_width, petal_length, petal_width",
    )


@app.get("/")
def read_root():
    """Stato del servizio."""
    return {"status": "ok", "service": "iris-classifier"}


@app.post("/predict")
def predict(payload: IrisFeatures):
    """Riceve 4 numeri e restituisce la classe prevista."""
    prediction = model.predict([payload.features])[0]
    return {
        "predicted_class_index": int(prediction),
        "predicted_class_name": CLASS_NAMES[int(prediction)],
    }
