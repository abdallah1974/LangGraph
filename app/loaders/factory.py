from pathlib import Path

from app.loaders.base import BaseLoader
from app.loaders.pdf_loader import PDFLoader
from app.loaders.docx_loader import DOCXLoader
from app.loaders.text_loader import TextLoader


class LoaderFactory:

    _loaders = {
        ".pdf": PDFLoader,
        ".docx": DOCXLoader,
        ".txt": TextLoader,
        ".md": TextLoader,
    }

    @classmethod
    def get_loader(cls, file_path: str) -> BaseLoader:

        extension = Path(file_path).suffix.lower()

        loader_class = cls._loaders.get(extension)

        if not loader_class:
            supported = ", ".join(cls._loaders.keys())

            raise ValueError(
                f"Unsupported file type: {extension}. "
                f"Supported types: {supported}"
            )

        return loader_class(file_path)