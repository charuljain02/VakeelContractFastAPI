
from fastapi import FastAPI

from app.database import init_db
from app.routes.contracts import router as contracts_router
from app.routes.analysis import router as analysis_router

app = FastAPI(
    title="Vakeel Contract API",
    description="AI-Powered Contract Analysis using Gemini",
    version="1.0.0",
)


@app.on_event("startup")
async def startup_event():
    init_db()


@app.get("/")
async def root():
    return {
        "app": "Vakeel Contracts API",
        "version": "1.0.0",
        "endpoints": {
            "POST /contracts/upload": "Upload a PDF or TXT contract for analysis",
            "GET /contracts/": "Retrieve all uploaded contracts",
            "GET /contracts/{contract_id}": "Retrieve a specific contract by ID",

            "POST /analysis/analyse/{contract_id}": "Analyze a contract using AI and generate insights",
            "GET /analysis/{analysis_id}": "Retrieve a specific analysis by analysis ID",
            "GET /analysis/": "Retrieve all analyses performed",
            "GET /analysis/contract/{contract_id}": "Retrieve all analyses for a specific contract"
        }
    }


app.include_router(contracts_router)
app.include_router(analysis_router)
