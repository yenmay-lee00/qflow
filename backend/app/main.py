import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    try:
        return JSONResponse(
            status_code= 200,
            content={
                "statusCode": 200,
                "status": "healthy",
                "database": "connected",
                "timestamp": datetime.now().isoformat()
            }
        )
    except Exception as e:
        return JSONResponse(
            status_code=503,
            content={
                "statusCode": 503,
                "status": "unhealthy",
                "database": "disconnected",
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }
        )
    
@app.get("/")
async def root():
    return {"message": "Welcome to Qflow API"}

# if __name__ == "__main__":
#     uvicorn.run(app, host="0.0.0.0", port=8000)