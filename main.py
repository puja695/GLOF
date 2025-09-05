from fastapi import FastAPI
from routes.api import router as api_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="GLOF Monitoring System")

# Allow all CORS origins (adjust for security in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(api_router)

@app.get("/")
def read_root():
    return {"message": "🌍 GLOF Monitoring Backend is Live!"}
