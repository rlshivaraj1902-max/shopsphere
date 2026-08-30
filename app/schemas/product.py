from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = Field(
        default=None,
        max_length=500
    )
    image_url: str | None = Field(
        default=None,
        max_length=1000
    )
    price: float = Field(gt=0)     #greater than 0
    stock: int = Field(ge=0)        # greater thab or equal to 0
    category_id: int = Field(gt=0)

class ProductUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )
    description: str | None = Field(
        default=None,
        max_length=500
    )
    image_url: str | None = Field(
        default=None,
        max_length=1000
    )
    price: float | None = Field(
        default=None,
        gt=0
    )
    stock: int | None = Field(
        default=None,
        ge=0
    )


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None
    image_url: str | None
    price: float
    stock: int
    category_id: int

    model_config = ConfigDict(from_attributes=True)