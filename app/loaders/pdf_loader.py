from typing import List

from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader

from app.loaders.base import BaseLoader


class PDFLoader(BaseLoader):

    def load(self) -> List[Document]:
        loader = PyPDFLoader(str(self.file_path))

        documents = loader.load()

        for document in documents:
            document.metadata["file_name"] = self.file_path.name
            document.metadata["file_type"] = "pdf"

        return documents