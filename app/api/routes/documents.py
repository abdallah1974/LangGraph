from fastapi import APIRouter, UploadFile, File, HTTPException, Depends

from app.core.services import get_document_service
from app.services.document_service import DocumentService

import logging

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt",
    ".md",
}


@router.post("/upload")
def upload_document(
    file: UploadFile = File(...),
    document_service: DocumentService = Depends(
        get_document_service
    ),
):

    extension = ""

    if file.filename:
        extension = file.filename.lower().split(".")[-1]
        extension = f".{extension}"

    if extension not in ALLOWED_EXTENSIONS:

        raise HTTPException(
            status_code=400,
            detail=(
                f"Unsupported file type: {extension}. "
                f"Supported types: "
                f"{', '.join(ALLOWED_EXTENSIONS)}"
            ),
        )

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required.",
        )

    try:

        result = document_service.upload_and_index(
            file
        )

        return result

    except Exception:
        logger.exception("Document upload failed")
        raise HTTPException(
            status_code=500,
            detail="Document processing failed"
        )