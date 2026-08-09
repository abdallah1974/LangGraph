from pydantic import BaseModel, Field


class RetrieveRequest(BaseModel):

    query: str = Field(
        ...,
        min_length=1
    )

    top_k: int = Field(
        default=5,
        ge=1,
        le=20
    )


class RerankRequest(BaseModel):

    query: str = Field(
        ...,
        min_length=1,
    )

    retrieve_k: int = Field(
        default=20,
        ge=1,
        le=50,
    )

    top_k: int = Field(
        default=5,
        ge=1,
        le=20,
    )