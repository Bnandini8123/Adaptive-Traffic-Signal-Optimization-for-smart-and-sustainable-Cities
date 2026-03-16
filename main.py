
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import uvicorn
import asyncio
import os
from typing import List, Dict
import simulator
import prediction
import optimizer
import database
import models
from sqlalchemy.orm import Session

# Initialize Database
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Smart City Traffic Optimization API")

# Enable CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global state
sim = simulator.TrafficSimulator()
predictor = prediction.CongestionPredictor()
optimizer_engine = optimizer.SignalOptimizer()

@app.get("/api/traffic")
async def get_traffic(db: Session = Depends(database.get_db)):
    # Update simulation
    sim.update()
    data = sim.get_state()
    
    # Save to database
    for intersection_id, intersect in data.items():
        db_entry = models.TrafficHistory(
            intersection_id=intersection_id,
            vehicle_count=intersect["vehicles"],
            density=intersect["density"],
            signal_state=intersect["signal"]
        )
        db.add(db_entry)
    db.commit()

    # Run optimization
    optimized_state = optimizer_engine.optimize(data)

    # Get predictions
    predictions = predictor.predict(sim.history)
    
    return {
        "intersections": optimized_state,
        "predictions": predictions
    }

@app.get("/api/routes")
async def get_route_recommendations():
    # Mock route recommendations based on predictions
    history = simulator.history
    predictions = predictor.predict(history)
    
    routes = [
        {"id": "R1", "name": "Main Route", "status": "CONGESTED" if predictions.get("INT-002") == "CRITICAL" else "CLEAR", "time": "25m"},
        {"id": "R2", "name": "Bypass North", "status": "FAST", "time": "18m"},
        {"id": "R3", "name": "River Road", "status": "MODERATE", "time": "22m"}
    ]
    return routes

# Serve frontend (we will build this next)
app.mount("/", StaticFiles(directory="public", html=True), name="public")

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8001))
    uvicorn.run(app, host="0.0.0.0", port=port)
