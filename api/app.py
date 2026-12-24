from fastapi import FastAPI
from battery_model.battery_signals import generate_battery_signals
app=FastAPI()

result=generate_battery_signals()
@app.get("/health")
def health_check():
    return {"status":"Healthy"}

@app.get("/battery/signals")
def generate_battery_signals():
    return result

