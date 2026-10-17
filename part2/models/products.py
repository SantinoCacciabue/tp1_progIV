from typing import List

from pydantic import BaseModel


class ProductBase(BaseModel):
    name: str
    category: str
    price: float
    available: bool = True


class Product(ProductBase):
    id: int


class ProductUpdate(BaseModel):
    name: str | None = None
    category: str | None = None
    price: float | None = None
    available: bool | None = None


class GetProductsResponse(BaseModel):
    products: List[Product]


class CreateProductResponse(BaseModel):
    message: str


class DeleteProductResponse(BaseModel):
    message: str


class UpdateProductResponse(BaseModel):
    product: Product
