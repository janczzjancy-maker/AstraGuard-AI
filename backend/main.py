
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.threat_analysis import router as threat_router
from backend.api.analytics import router as analytics_router
from backend.api.reports import router as reports_router

app = FastAPI(
    title="AstraGuard AI",
    description="Autonomous AI Cyber Threat Intelligence Platform",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Threat Analysis API
app.include_router(
    threat_router,
    prefix="/api/threat",
    tags=["Threat Analysis"]
)

# Security Analytics API
app.include_router(
    analytics_router,
    prefix="/api/analytics",
    tags=["Security Analytics"]
)

# PDF Reports API
app.include_router(
    reports_router,
    prefix="/api/reports",
    tags=["PDF Reports"]
)


@app.get("/")
def home():
    return {
        "project": "AstraGuard AI",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
