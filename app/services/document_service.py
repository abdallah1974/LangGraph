import shutil
from pathlib import Path
from uuid import uuid4

from app.ingestion.pipeline import IngestionPipeline


class DocumentService:

    def __init__(self):
        self.ingestion_pipeline = IngestionPipeline()

        self.upload_directory = Path("data/uploads")
        self.upload_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

    def upload_and_index(self, file):

        document_id = str(uuid4())

        file_extension = Path(file.filename).suffix.lower()

        stored_filename = (
            f"{document_id}{file_extension}"
        )

        file_path = (
            self.upload_directory /
            stored_filename
        )

        # Save uploaded file
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(
                file.file,
                buffer,
            )

        # Ingest into vector database
        result = self.ingestion_pipeline.ingest(
            str(file_path)
        )

        return {
            "document_id": document_id,
            "file_name": file.filename,
            "stored_path": str(file_path),
            "documents": result["documents"],
            "chunks": result["chunks"],
            "status": "indexed",
        }