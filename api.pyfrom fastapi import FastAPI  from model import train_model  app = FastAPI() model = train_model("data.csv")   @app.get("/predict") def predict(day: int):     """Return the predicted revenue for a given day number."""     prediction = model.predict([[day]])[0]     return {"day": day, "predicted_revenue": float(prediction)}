from fastapi import FastAPI

from model import train_model

app = FastAPI()
model = train_model("data.csv")


@app.get("/predict")
def predict(day: int):
    """Return the predicted revenue for a given day number."""
    prediction = model.predict([[day]])[0]
    return {"day": day, "predicted_revenue": float(prediction)}
