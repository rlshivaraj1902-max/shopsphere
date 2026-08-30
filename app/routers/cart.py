from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.cart import Cart, CartItem
from app.models.product import Product
from app.schemas.cart import CartItemCreate, CartItemUpdate,  CartResponse
from app.auth import get_current_user


router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


@router.post("")
def add_to_cart(
    item: CartItemCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)    #It means the endpoint requires authentication.
):
    # 1. Check whether the product exists
    product = db.query(Product).filter(
        Product.id == item.product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    # 2. Find the user's cart
    cart = db.query(Cart).filter(
        Cart.user_id == current_user.id
    ).first()

    # 3. Create a cart if the user doesn't have one
    if not cart:
        cart = Cart(user_id=current_user.id)
        db.add(cart)
        db.commit()
        db.refresh(cart)

    # 4. Check whether product is already in cart
    cart_item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id,
        CartItem.product_id == item.product_id
    ).first()

    if cart_item:
        cart_item.quantity += item.quantity
    else:
        cart_item = CartItem(
            cart_id=cart.id,
            product_id=item.product_id,
            quantity=item.quantity
        )
        db.add(cart_item)

    db.commit()
    db.refresh(cart_item)

    return {
        "message": "Product added to cart",
        "cart_item_id": cart_item.id,
        "product_id": cart_item.product_id,
        "quantity": cart_item.quantity
    }


@router.get("", response_model=CartResponse)
def get_cart(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    cart = db.query(Cart).filter(
        Cart.user_id == current_user.id
    ).first()

    if not cart:
        return {
            "id": None,
            "user_id": current_user.id,
            "items": []
        }

    return {
        "id": cart.id,
        "user_id": cart.user_id,
        "items": cart.items
    }


@router.put("/{item_id}")
def update_cart_item(
    item_id: int,
    item: CartItemUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    cart_item = (
        db.query(CartItem)
        .join(Cart)
        .filter(
            CartItem.id == item_id,       #This is a security check.
            Cart.user_id == current_user.id    #We don't want User A to modify User B's cart item simply by guessing its ID.
        )
        .first()
    )

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    if item.quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be greater than 0"
        )

    cart_item.quantity = item.quantity

    db.commit()
    db.refresh(cart_item)

    return {
        "message": "Cart item updated",
        "cart_item_id": cart_item.id,
        "product_id": cart_item.product_id,
        "quantity": cart_item.quantity
    }



@router.delete("/{item_id}")
def delete_cart_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    cart_item = (
        db.query(CartItem)
        .join(Cart)
        .filter(
            CartItem.id == item_id,
            Cart.user_id == current_user.id
        )
        .first()
    )

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    db.delete(cart_item)
    db.commit()

    return {
        "message": "Cart item removed successfully"
    }