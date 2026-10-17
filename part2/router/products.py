from fastapi import APIRouter, HTTPException, status
from models.products import (
    CreateProductResponse,
    DeleteProductResponse,
    GetProductsResponse,
    Product,
    ProductUpdate,
    UpdateProductResponse,
)

router = APIRouter()

productos: list[Product] = [
    Product(id=1, name="Teclado", category="Periféricos", price=25.99),
    Product(id=2, name="Monitor", category="Pantallas", price=199.99),
]


@router.get("/products")
def get_products() -> GetProductsResponse:
    return GetProductsResponse(products=productos)


@router.get("/products/available")
def get_available_products() -> GetProductsResponse:
    return GetProductsResponse(
        products=[product for product in productos if product.available]
    )


@router.delete("/products/{id}")
def delete_product(id: int) -> DeleteProductResponse:
    for product in productos:
        if product.id == id:
            productos.remove(product)
            return DeleteProductResponse(message="Producto eliminado")

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Producto no encontrado",
    )


@router.post("/products")
def create_product(product: Product) -> CreateProductResponse:
    productos.append(product)
    return CreateProductResponse(message="Producto creado")


@router.put("/products/{id}")
def update_product(id: int, product: ProductUpdate) -> UpdateProductResponse:
    for existing_product in productos:
        if existing_product.id == id:
            if product.name is not None:
                existing_product.name = product.name
            if product.category is not None:
                existing_product.category = product.category
            if product.price is not None:
                existing_product.price = product.price
            if product.available is not None:
                existing_product.available = product.available
            return UpdateProductResponse(product=existing_product)

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Producto no encontrado",
    )
