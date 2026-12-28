
from fastapi import APIRouter, UploadFile, File, HTTPException
from bson import ObjectId
import os
import uuid

from app.database import contracts_collection
from app.config import ALLOWED_EXTENSIONS, MAX_FILE_SIZE_MB, UPLOAD_DIR
from app.service.document_parser import extract_text
from app.models.models import Contract

router = APIRouter(
    prefix="/contracts",
    tags=["contracts"],
)


@router.post("/upload")
async def upload_contract(file: UploadFile = File(...)):
    """
    Upload a PDF or TXT contract for analysis.
    """

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is missing."
        )

    # Check file extension
    ext = os.path.splitext(file.filename)[1].lower()

    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="File type not allowed. Only PDF and TXT files are allowed."
        )

    # Read file content
    content = await file.read()

    # Check file size
    size_mb = len(content) / (1024 * 1024)

    if size_mb > MAX_FILE_SIZE_MB:
        raise HTTPException(
            status_code=400,
            detail="File size exceeds the maximum allowed limit."
        )

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    # Create upload directory
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    # Generate unique filename
    unique_name = f"{uuid.uuid4().hex}{ext}"
    file_path = os.path.join(UPLOAD_DIR, unique_name)

    try:
        # Save uploaded file
        with open(file_path, "wb") as f:
            f.write(content)

        # Extract text from document
        parsed = extract_text(file_path)

        # Create Contract model
        contract_data = Contract(
            filename=unique_name,
            original_name=file.filename,
            text_content=parsed["text"],
            page_count=int(parsed["page_count"]),
            word_count=int(parsed["word_count"]),
        )

        # Convert model into dictionary
        doc = contract_data.model_dump()

        # Store contract in MongoDB
        result = contracts_collection.insert_one(doc)

        # Add MongoDB ID to response
        contract_data = contract_data.model_copy(
            update={"id": str(result.inserted_id)}
        )

        return {
            "message": "File uploaded and processed successfully",
            "contract": contract_data.model_dump(),
            "id": contract_data.id
        }

    except HTTPException:
        raise

    except Exception as e:
        # Remove saved file if processing or database insertion fails
        if os.path.exists(file_path):
            os.remove(file_path)

        raise HTTPException(
            status_code=500,
            detail=f"Contract processing failed: {str(e)}"
        )

    finally:
        await file.close()


@router.get("/")
async def list_contracts():
    """
    List all uploaded contracts.
    """

    contracts = []

    for doc in contracts_collection.find({}, {"text_content": 0}):
        mongo_id = str(doc.pop("_id"))

        contract = Contract(**doc)
        contract.id = mongo_id

        contracts.append(contract.model_dump())

    return {"Contracts": contracts}


@router.get("/{contract_id}")
async def get_contract(contract_id: str):
    """
    Retrieve a specific contract by its ID.
    """

    # Validate MongoDB ObjectId
    if not ObjectId.is_valid(contract_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid contract ID."
        )

    # Find contract using ObjectId
    doc = contracts_collection.find_one(
        {"_id": ObjectId(contract_id)}
    )

    if not doc:
        raise HTTPException(
            status_code=404,
            detail="Contract not found."
        )

    mongo_id = str(doc.pop("_id"))

    contract = Contract(**doc)
    contract.id = mongo_id

    return {"Contract": contract.model_dump()}
