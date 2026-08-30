from fastapi import APIRouter, Depends, HTTPException,Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth import get_current_admin
from app.models.product import Product
from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post(
    "",
    response_model=ProductResponse,
    status_code=201
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    new_product = Product(
        name=product.name,
        description=product.description,
        image_url=product.image_url,
        price=product.price,
        stock=product.stock,
        category_id=product.category_id
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product



@router.get("")
def get_products(
    search: str | None = None,
    category_id: int | None = None,
    productId: list[int] | None = Query(default=None, description="One or many product IDs to fetch."),
    productIds: list[int] | None = Query(default=None, description="Alternative alias for product IDs."),
    min_price: float | None = None,
    max_price: float | None = None,
    skip: int = 0,
    limit: int | None = Query(default=None, ge=1),
    db: Session = Depends(get_db)
):
    query = db.query(Product)

    if search:
        query = query.filter(
            Product.name.ilike(f"%{search}%")
        )

    if category_id:
        query = query.filter(
            Product.category_id == category_id
        )

    product_ids = productId or productIds or []
    if product_ids:
        query = query.filter(
            Product.id.in_(list(dict.fromkeys(product_ids)))
        )

    if min_price is not None:
        query = query.filter(
            Product.price >= min_price
        )

    if max_price is not None:
        query = query.filter(
            Product.price <= max_price
        )

    query = query.offset(skip)
    if limit is not None:
        query = query.limit(limit)

    return query.all()


@router.get("/search", response_model=list[ProductResponse])
def search_products_by_category(
    search: str | None = None,
    categoryId: list[int] | None = Query(default=None, description="One or many category IDs to fetch products from."),
    categoryIds: list[int] | None = Query(default=None, description="Alternative alias for category IDs."),
    productId: list[int] | None = Query(default=None, description="One or many product IDs to fetch."),
    productIds: list[int] | None = Query(default=None, description="Alternative alias for product IDs."),
    min_price: float | None = None,
    max_price: float | None = None,
    skip: int = 0,
    limit: int | None = Query(default=None, ge=1),
    db: Session = Depends(get_db)
):
    query = db.query(Product)

    if search:
        query = query.filter(
            Product.name.ilike(f"%{search}%")
        )

    category_ids = categoryId or categoryIds or []
    if category_ids:
        query = query.filter(
            Product.category_id.in_(list(dict.fromkeys(category_ids)))
        )

    product_ids = productId or productIds or []
    if product_ids:
        query = query.filter(
            Product.id.in_(list(dict.fromkeys(product_ids)))
        )

    if min_price is not None:
        query = query.filter(
            Product.price >= min_price
        )

    if max_price is not None:
        query = query.filter(
            Product.price <= max_price
        )

    query = query.offset(skip)
    if limit is not None:
        query = query.limit(limit)

    return query.all()


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


@router.put("/{product_id}")
def update_product(
    product_id: int,
    product_data: ProductCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    product.name = product_data.name
    product.description = product_data.description
    product.image_url = product_data.image_url
    product.price = product_data.price
    product.stock = product_data.stock
    product.category_id = product_data.category_id

    db.commit()
    db.refresh(product)

    return product


@router.patch("/{product_id}", response_model=ProductResponse)
def update_product_partial(
    product_id: int,
    product_data: ProductUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    update_data = product_data.model_dump(
        exclude_unset=True
    )

    for field, value in update_data.items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)

    return product



@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    db.delete(product)
    db.commit()

    return {
        "message": "Product deleted successfully"
    }