import shutil
from pathlib import Path
from typing import Optional
from uuid import uuid4

from app.ingestion.pipeline import IngestionPipeline
from app.retrieval.vector_store import VectorStoreService


class DocumentService:

    def __init__(
        self,
        vector_store: Optional[VectorStoreService] = None,
    ):

        self.ingestion_pipeline = IngestionPipeline(
            vector_store=vector_store
        )

        self.upload_directory = Path(
            "data/uploads"
        )

        self.upload_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

    # ============================================================
    # UPLOAD + INDEX DOCUMENT
    # ============================================================

    def upload_and_index(self, file):

        # --------------------------------------------------------
        # 1. Generate document ID
        # --------------------------------------------------------

        document_id = str(uuid4())

        # --------------------------------------------------------
        # 2. Get file extension
        # --------------------------------------------------------

        file_extension = (
            Path(file.filename)
            .suffix
            .lower()
        )

        # --------------------------------------------------------
        # 3. Create unique stored filename
        # --------------------------------------------------------

        stored_filename = (
            f"{document_id}{file_extension}"
        )

        file_path = (
            self.upload_directory
            / stored_filename
        )

        # --------------------------------------------------------
        # 4. Save uploaded file
        # --------------------------------------------------------

        with file_path.open("wb") as buffer:

            shutil.copyfileobj(
                file.file,
                buffer,
            )

        # --------------------------------------------------------
        # 5. Ingest document
        # --------------------------------------------------------

        result = (
            self.ingestion_pipeline.ingest(
                str(file_path)
            )
        )

        # --------------------------------------------------------
        # 6. Return indexing result
        # --------------------------------------------------------

        return {

            "document_id":
                document_id,

            "file_name":
                file.filename,

            "stored_path":
                str(file_path),

            # Original loaded documents
            "documents":
                result["documents"],

            # Semantic parent chunks
            "parents":
                result["parents"],

            # Recursive child chunks
            "children":
                result["children"],

            "status":
                "indexed",
        }