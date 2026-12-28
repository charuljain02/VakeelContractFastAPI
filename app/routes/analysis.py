
from fastapi import APIRouter, HTTPException
from bson import ObjectId

from app.config import GEMINI_API_KEY
from app.database import contracts_collection, analysis_collection
from app.service.gemini_analyse import analyze_contract

router = APIRouter(
    prefix="/analysis",
    tags=["analysis"],
)


# Convert MongoDB ObjectId values into JSON-compatible strings
def convert_object_ids(obj):
    if isinstance(obj, list):
        return [convert_object_ids(item) for item in obj]

    if isinstance(obj, dict):
        new_obj = {}

        for key, value in obj.items():
            if key == "_id":
                new_obj["id"] = str(value)
            else:
                new_obj[key] = convert_object_ids(value)

        return new_obj

    if isinstance(obj, ObjectId):
        return str(obj)

    return obj


@router.post("/analyse/{contract_id}")
async def analyse_contract(contract_id: str):
    """
    Analyze a contract using AI and return insights.
    """

    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="AI API key is not configured"
        )

    if not ObjectId.is_valid(contract_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid contract ID"
        )

    contract = contracts_collection.find_one(
        {"_id": ObjectId(contract_id)}
    )

    if not contract:
        raise HTTPException(
            status_code=404,
            detail="Contract not found"
        )

    if not contract.get("text_content"):
        raise HTTPException(
            status_code=400,
            detail="Contract has no text content to analyze"
        )

    contracts_collection.update_one(
        {"_id": ObjectId(contract_id)},
        {"$set": {"analysis_status": "in_progress"}}
    )

    result = await analyze_contract(
        contract_id,
        contract["text_content"]
    )

    doc = result.model_dump()

    insert_result = analysis_collection.insert_one(doc)

    result.id = str(insert_result.inserted_id)

    contracts_collection.update_one(
        {"_id": ObjectId(contract_id)},
        {"$set": {"analysis_status": "completed"}}
    )

    return {
        "message": "Contract analyzed successfully",
        "analysis": result.model_dump(),
        "id": result.id
    }


@router.get("/{analysis_id}")
def get_analysis(analysis_id: str):
    """
    Retrieve the results of a specific analysis by ID.
    """

    if not ObjectId.is_valid(analysis_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid analysis ID"
        )

    analysis = analysis_collection.find_one(
        {"_id": ObjectId(analysis_id)}
    )

    if not analysis:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found"
        )

    return {
        "analysis": convert_object_ids(analysis)
    }


@router.get("/")
def list_analyses():
    """
    List all analyses performed.
    """

    analyses = [
        convert_object_ids(doc)
        for doc in analysis_collection.find({})
    ]

    return {"analyses": analyses}


@router.get("/contract/{contract_id}")
async def get_analyses_for_contract(contract_id: str):
    """
    Get all analyses for a specific contract.
    """

    if not ObjectId.is_valid(contract_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid contract ID"
        )

    analyses = []

    cursor = analysis_collection.find(
        {"contract_id": contract_id}
    )

    for doc in cursor:
        analyses.append(convert_object_ids(doc))

    return {
        "analyses": analyses,
        "total": len(analyses)
    }
