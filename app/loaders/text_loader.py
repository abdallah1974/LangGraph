from typing import List

from langchain_core.documents import Document
from langchain_community.document_loaders import TextLoader as LangChainTextLoader

from app.loaders.base import BaseLoader


class TextLoader(BaseLoader):

    def load(self) -> List[Document]:
        loader = LangChainTextLoader(
            str(self.file_path),
            encoding="utf-8"
        )

        documents = loader.load()

        file_type = self.file_path.suffix.lower().replace(".", "")

        for document in documents:
            document.metadata["file_name"] = self.file_path.name
            document.metadata["file_type"] = file_type

        return documents