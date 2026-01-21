"""
Cortana Assistant - FastAPI Main Application
"""
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router
import logging
import uvicorn

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Cortana Assistant API",
    description="Halo-inspired AI voice assistant",
    version="0.1.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Will restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(router, prefix="/api")

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "Cortana Assistant API",
        "status": "online",
        "version": "0.1.0"
    }

# WebSocket endpoint for real-time voice chat
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    logger.info("WebSocket connection established")
    
    try:
        while True:
            data = await websocket.receive_text()
            logger.info(f"Received: {data}")
            
            # Echo back for now (will integrate Cortana brain later)
            await websocket.send_text(f"Cortana: {data}")
            
    except WebSocketDisconnect:
        logger.info("WebSocket connection closed")

# Startup event
@app.on_event("startup")
async def startup_event():
    logger.info("Cortana Assistant API starting up...")
    logger.info("Initializing services...")
    # Will initialize Cortana brain, database, speech service here

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Cortana Assistant API shutting down...")

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
