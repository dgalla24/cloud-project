import fastapi
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import database

class Metric(BaseModel):
    timestamp: float
    cpu: float
    memory: float


app = fastapi.FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

database.init_db()

@app.post("/metrics")
async def post(metric: Metric):
    database.insert_metric(metric.timestamp, metric.cpu, metric.memory)
    return {"message": "Received data"}

@app.get("/metrics")
async def get():
    return database.get_all_metrics()
