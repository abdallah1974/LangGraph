from typing import List

from langchain_core.documents import Document

from app.loaders.base import BaseLoader


class LangChainDocumentLoader(BaseLoader):

    def load(self) -> List[Document]:

        extension = (
            self.file_path
            .suffix
            .lower()
        )

        documents = []

        # ============================================================
        # TXT
        # ============================================================

        if extension == ".txt":

            from langchain_community.document_loaders import (
                TextLoader,
            )

            loader = TextLoader(
                str(self.file_path),
                encoding="utf-8",
            )

            documents = loader.load()

        # ============================================================
        # CSV
        # ============================================================

        elif extension == ".csv":

            from langchain_community.document_loaders import (
                CSVLoader,
            )

            loader = CSVLoader(
                str(self.file_path)
            )

            documents = loader.load()

        # ============================================================
        # JSON
        # ============================================================

        elif extension == ".json":

            from langchain_community.document_loaders import (
                JSONLoader,
            )

            loader = JSONLoader(
                file_path=str(
                    self.file_path
                ),
                jq_schema=".",
                text_content=False,
            )

            documents = loader.load()

        # ============================================================
        # OTHER FORMATS
        # ============================================================

        else:

            from langchain_community.document_loaders import (
                UnstructuredFileLoader,
            )

            loader = UnstructuredFileLoader(
                str(self.file_path)
            )

            documents = loader.load()

        # ============================================================
        # ADD METADATA
        # ============================================================

        for document in documents:

            document.metadata[
                "file_name"
            ] = self.file_path.name

            document.metadata[
                "file_type"
            ] = (
                self.file_path
                .suffix
                .lower()
                .replace(".", "")
            )

            document.metadata[
                "source"
            ] = "langchain"

            document.metadata[
                "chunk_type"
            ] = "text"

        return documents