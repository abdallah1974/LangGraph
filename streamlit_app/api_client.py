"""
Thin wrapper around the FastAPI backend.

Every function returns either the parsed JSON response, or raises
APIError with a message that's safe to show directly in the UI.
"""

from typing import Optional

import requests


class APIError(Exception):
    """Raised whenever a backend call fails, with a UI-friendly message."""


def _raise_for_backend_error(response: requests.Response) -> None:

    if response.ok:
        return

    detail = None

    try:
        payload = response.json()
        detail = payload.get("detail")
    except ValueError:
        pass

    if not detail:
        detail = response.text or f"HTTP {response.status_code}"

    raise APIError(f"{response.status_code}: {detail}")


def check_health(base_url: str, timeout: float = 5.0) -> bool:

    try:
        response = requests.get(
            f"{base_url}/health",
            timeout=timeout,
        )
        return response.ok
    except requests.exceptions.RequestException:
        return False


def upload_document(
    base_url: str,
    filename: str,
    file_bytes: bytes,
    content_type: Optional[str] = None,
    timeout: float = 600.0,
) -> dict:
    """
    POST /documents/upload

    Document parsing (Docling + OCR) and embedding can take a while
    for large or scanned PDFs, hence the generous default timeout.
    """

    try:
        response = requests.post(
            f"{base_url}/documents/upload",
            files={
                "file": (
                    filename,
                    file_bytes,
                    content_type or "application/octet-stream",
                )
            },
            timeout=timeout,
        )
    except requests.exceptions.ConnectionError as error:
        raise APIError(
            "Could not reach the backend. Is the FastAPI server "
            "running (uvicorn app.main:app)?"
        ) from error
    except requests.exceptions.Timeout as error:
        raise APIError(
            "The upload timed out. Large or scanned documents can "
            "take a while to OCR and index — try again, or increase "
            "the timeout."
        ) from error

    _raise_for_backend_error(response)

    return response.json()


def ask(base_url: str, query: str, timeout: float = 120.0) -> dict:
    """POST /ask"""

    try:
        response = requests.post(
            f"{base_url}/ask",
            json={"query": query},
            timeout=timeout,
        )
    except requests.exceptions.ConnectionError as error:
        raise APIError(
            "Could not reach the backend. Is the FastAPI server "
            "running (uvicorn app.main:app)?"
        ) from error
    except requests.exceptions.Timeout as error:
        raise APIError(
            "The request timed out waiting for an answer."
        ) from error

    _raise_for_backend_error(response)

    return response.json()


def retrieve(
    base_url: str,
    query: str,
    top_k: int = 5,
    timeout: float = 60.0,
) -> dict:
    """POST /retrieve"""

    try:
        response = requests.post(
            f"{base_url}/retrieve",
            json={"query": query, "top_k": top_k},
            timeout=timeout,
        )
    except requests.exceptions.ConnectionError as error:
        raise APIError(
            "Could not reach the backend. Is the FastAPI server "
            "running (uvicorn app.main:app)?"
        ) from error
    except requests.exceptions.Timeout as error:
        raise APIError("The retrieval request timed out.") from error

    _raise_for_backend_error(response)

    return response.json()


def rerank(
    base_url: str,
    query: str,
    retrieve_k: int = 20,
    top_k: int = 5,
    timeout: float = 60.0,
) -> dict:
    """POST /rerank"""

    try:
        response = requests.post(
            f"{base_url}/rerank",
            json={
                "query": query,
                "retrieve_k": retrieve_k,
                "top_k": top_k,
            },
            timeout=timeout,
        )
    except requests.exceptions.ConnectionError as error:
        raise APIError(
            "Could not reach the backend. Is the FastAPI server "
            "running (uvicorn app.main:app)?"
        ) from error
    except requests.exceptions.Timeout as error:
        raise APIError("The rerank request timed out.") from error

    _raise_for_backend_error(response)

    return response.json()
