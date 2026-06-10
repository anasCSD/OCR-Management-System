from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

import shutil
import uuid
import json
from pathlib import Path

from sqlalchemy.orm import Session

from fastapi import Depends

from database.dependencies import get_db
from database.models import OCRRecord

from services.ocr_service import extract_document
#from backend.services.ocr_service import extract_document

router = APIRouter()


@router.post("/ocr")
async def ocr(
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    Path("uploads").mkdir(
        exist_ok=True
    )

    filename = (
        str(uuid.uuid4())
        + "_"
        + image.filename
    )

    filepath = (
        "uploads/"
        + filename
    )

    with open(filepath, "wb") as buffer:

        shutil.copyfileobj(
            image.file,
            buffer
        )

    result = extract_document(filepath)

    record = OCRRecord(
        image_name=filename,
        image_path=filepath,
        ocr_json=json.dumps(
            result,
            ensure_ascii=False
        )
    )

    db.add(record)

    db.commit()

    db.refresh(record)

    return {
        "id": record.id,
        "ocr_result": result
    }