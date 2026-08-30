from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import Base, SessionLocal, engine

# Import models so SQLAlchemy knows about them
from app.models.user import User
from app.models.category import Category
from app.models.product import Product
from app.models.cart import Cart, CartItem
from app.models.order import Order, OrderItem

# Import routers
from app.routers.user import router as user_router
from app.routers.category import router as category_router
from app.routers.products import router as product_router
from app.routers.cart import router as cart_router
from app.routers.order import router as order_router


def ensure_product_image_column() -> None:
    with engine.begin() as connection:
        connection.execute(
            text("ALTER TABLE products ADD COLUMN IF NOT EXISTS image_url VARCHAR")
        )


def seed_database() -> None:
    db: Session = SessionLocal()

    try:
        category_names = [
            "Electronics",
            "Fashion",
            "Home & Living",
            "Sports",
            "Books",
            "Beauty",
            "Groceries"
        ]

        category_map = {}
        for category in db.query(Category).all():
            category_map.setdefault(category.name.strip().lower(), category)

        for name in category_names:
            key = name.strip().lower()
            if key not in category_map:
                category = Category(name=name)
                db.add(category)
                db.commit()
                db.refresh(category)
                category_map[key] = category

        db.commit()
        category_map = {category.name.strip().lower(): category for category in db.query(Category).all()}

        product_catalog = {
            "Electronics": [
                {"name": "Wireless Headphones", "description": "Premium over-ear wireless headphones with active noise cancellation for immersive listening and long commutes.", "price": 129.99, "stock": 25, "image_url": "https://images.unsplash.com/photo-1546435770-a3e426bf472b?auto=format&fit=crop&w=900&q=80"},
                {"name": "Smart Watch", "description": "Track workouts, notifications, and health metrics with a sleek AMOLED smartwatch built for daily performance.", "price": 199.99, "stock": 18, "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=900&q=80"},
                {"name": "Bluetooth Speaker", "description": "Portable wireless speaker delivering rich bass, room-filling sound, and a 12-hour battery for weekend adventures.", "price": 89.99, "stock": 26, "image_url": "https://images.unsplash.com/photo-1518444065439-e933c06ce9cd?auto=format&fit=crop&w=900&q=80"},
                {"name": "USB-C Fast Charger", "description": "Compact fast charger with smart power delivery for phones, tablets, and other USB-C devices.", "price": 24.50, "stock": 55, "image_url": "https://images.unsplash.com/photo-1583394838336-acd977736f90?auto=format&fit=crop&w=900&q=80"},
                {"name": "Gaming Mouse", "description": "Ergonomic gaming mouse with precision tracking, programmable buttons, and ultra-smooth control.", "price": 49.99, "stock": 32, "image_url": "https://images.unsplash.com/photo-1527814050087-3793815479db?auto=format&fit=crop&w=900&q=80"}
            ],
            "Fashion": [
                {"name": "Cotton T-Shirt", "description": "Breathable everyday cotton tee with a relaxed fit and classic look that works for casual styling.", "price": 24.99, "stock": 50, "image_url": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?auto=format&fit=crop&w=900&q=80"},
                {"name": "Leather Backpack", "description": "Stylish everyday backpack with roomy storage, comfortable straps, and durable modern finish.", "price": 79.99, "stock": 22, "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=900&q=80"},
                {"name": "Classic Denim Jacket", "description": "Lightweight layered jacket designed for everyday wear, weather-ready comfort, and timeless styling.", "price": 94.99, "stock": 17, "image_url": "https://images.unsplash.com/photo-1529139574466-a303027c1d8b?auto=format&fit=crop&w=900&q=80"},
                {"name": "Running Sneakers", "description": "Comfortable sneakers built for daily movement, support, and long hours on the go.", "price": 67.50, "stock": 29, "image_url": "https://images.unsplash.com/photo-1543508282-6319a3e2621f?auto=format&fit=crop&w=900&q=80"},
                {"name": "Wool Scarf", "description": "Soft winter scarf in a neutral color that adds warmth and effortless layering to your outfit.", "price": 18.99, "stock": 40, "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=900&q=80"}
            ],
            "Home & Living": [
                {"name": "Ceramic Coffee Mug", "description": "Large ceramic mug for home or office use, designed for warm drinks and everyday comfort.", "price": 16.50, "stock": 40, "image_url": "https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?auto=format&fit=crop&w=900&q=80"},
                {"name": "Desk Lamp", "description": "Minimal LED desk lamp with adjustable brightness and a clean design for focused workspaces.", "price": 34.99, "stock": 30, "image_url": "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?auto=format&fit=crop&w=900&q=80"},
                {"name": "Air Fryer", "description": "Compact countertop appliance for healthier, quicker meals with crisp results and easy cleanup.", "price": 119.99, "stock": 12, "image_url": "https://images.unsplash.com/photo-1585518419759-7fe2e0fbf8a6?auto=format&fit=crop&w=900&q=80"},
                {"name": "Storage Basket", "description": "Woven storage basket that keeps shelves, rooms, and organizing spaces neat and stylish.", "price": 22.99, "stock": 34, "image_url": "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?auto=format&fit=crop&w=900&q=80"},
                {"name": "Throw Blanket", "description": "Soft knitted blanket with cozy texture for relaxing evenings, reading nooks, and bedroom styling.", "price": 27.99, "stock": 23, "image_url": "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?auto=format&fit=crop&w=900&q=80"}
            ],
            "Sports": [
                {"name": "Yoga Mat", "description": "Non-slip exercise mat for yoga, stretching, and core workouts with stable cushioning.", "price": 39.99, "stock": 35, "image_url": "https://images.unsplash.com/photo-1518611012118-696072aa579a?auto=format&fit=crop&w=900&q=80"},
                {"name": "Running Water Bottle", "description": "Insulated stainless steel bottle that keeps drinks cool and supports active everyday routines.", "price": 22.00, "stock": 45, "image_url": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?auto=format&fit=crop&w=900&q=80"},
                {"name": "Resistance Bands", "description": "Set of durable bands for strength, recovery, and full-body training at home or outdoors.", "price": 19.99, "stock": 41, "image_url": "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?auto=format&fit=crop&w=900&q=80"},
                {"name": "Fitness Tracker", "description": "Water-resistant tracker for steps, heart rate, sleep insights, and all-day movement goals.", "price": 57.00, "stock": 24, "image_url": "https://images.unsplash.com/photo-1576243340888-1f0d0d4774e3?auto=format&fit=crop&w=900&q=80"},
                {"name": "Gym Gloves", "description": "Comfortable gloves for weight training, grip support, and better control during workouts.", "price": 26.50, "stock": 28, "image_url": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?auto=format&fit=crop&w=900&q=80"}
            ],
            "Books": [
                {"name": "Python Programming Guide", "description": "Comprehensive beginner-to-advanced Python learning book with practical examples and coding exercises.", "price": 29.99, "stock": 12, "image_url": "https://images.unsplash.com/photo-1515879218367-8466d910aaa4?auto=format&fit=crop&w=900&q=80"},
                {"name": "Business Strategy Workbook", "description": "Action-oriented workbook that helps readers plan, prioritize, and execute effective strategies.", "price": 18.99, "stock": 15, "image_url": "https://images.unsplash.com/photo-1455390582262-044cdead277a?auto=format&fit=crop&w=900&q=80"},
                {"name": "Data Science Handbook", "description": "A practical introduction to data analysis, visualization, and turning insights into action.", "price": 35.99, "stock": 14, "image_url": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=900&q=80"},
                {"name": "Motivation Journal", "description": "Guided notebook for daily reflection, goal setting, and building productive habits.", "price": 12.75, "stock": 20, "image_url": "https://images.unsplash.com/photo-1517841905240-472988c2477d?auto=format&fit=crop&w=900&q=80"},
                {"name": "Novel Collection", "description": "A curated mix of bestselling fiction and character-driven stories for immersive reading time.", "price": 21.99, "stock": 19, "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?auto=format&fit=crop&w=900&q=80"}
            ],
            "Beauty": [
                {"name": "Vitamin C Serum", "description": "Brightening skincare serum designed to support radiant, hydrated, and healthy-looking skin.", "price": 31.50, "stock": 27, "image_url": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=900&q=80"},
                {"name": "Hydrating Face Cream", "description": "Lightweight moisturizer with aloe and hyaluronic acid for soft, balanced hydration.", "price": 26.75, "stock": 33, "image_url": "https://images.unsplash.com/photo-1571781926291-c477ebfd024b?auto=format&fit=crop&w=900&q=80"},
                {"name": "Makeup Brush Set", "description": "Professional brush set for blending, detailing, and achieving a smooth, polished finish.", "price": 28.99, "stock": 21, "image_url": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=900&q=80"},
                {"name": "Rosewater Toner", "description": "Refreshing facial toner for hydration, balance, and a clean, revitalized skincare routine.", "price": 23.95, "stock": 31, "image_url": "https://images.unsplash.com/photo-1556228578-8c89e6adf883?auto=format&fit=crop&w=900&q=80"},
                {"name": "Lip Balm Trio", "description": "Hydrating lip balm set with natural oils and vitamins for soft, nourished lips all day.", "price": 14.49, "stock": 38, "image_url": "https://images.unsplash.com/photo-1596462502278-27bfdc403348?auto=format&fit=crop&w=900&q=80"}
            ],
            "Groceries": [
                {"name": "Organic Rice Pack", "description": "Premium quality rice for everyday meals, family dinners, and easy meal prep routines.", "price": 14.99, "stock": 60, "image_url": "https://images.unsplash.com/photo-1586201375761-83865001e31d?auto=format&fit=crop&w=900&q=80"},
                {"name": "Fresh Fruit Basket", "description": "Seasonal fruit selection packed for healthy snacking, breakfast, and vibrant daily nutrition.", "price": 19.99, "stock": 18, "image_url": "https://images.unsplash.com/photo-1610832958506-aa56368176cf?auto=format&fit=crop&w=900&q=80"},
                {"name": "Olive Oil Bottle", "description": "Cold-pressed olive oil for cooking, dressings, and flavor-rich meals with wholesome quality.", "price": 16.49, "stock": 52, "image_url": "https://images.unsplash.com/photo-1474978528675-4a50a4508dc3?auto=format&fit=crop&w=900&q=80"},
                {"name": "Granola Mix", "description": "Nutty breakfast mix with oats, seeds, and dried fruit for a crunchy, energizing start.", "price": 11.50, "stock": 63, "image_url": "https://images.unsplash.com/photo-1509440159596-0249088772ff?auto=format&fit=crop&w=900&q=80"},
                {"name": "Coconut Water Pack", "description": "Refreshing coconut water pack for hydration, recovery, and naturally light daily refreshment.", "price": 12.99, "stock": 48, "image_url": "https://images.unsplash.com/photo-1547592180-85f173990554?auto=format&fit=crop&w=900&q=80"}
            ]
        }

        approved_product_names = {
            item["name"].strip().lower()
            for products in product_catalog.values()
            for item in products
        }

        stale_products = [
            product for product in db.query(Product).all()
            if product.name.strip().lower() not in approved_product_names
        ]

        if stale_products:
            stale_product_ids = [product.id for product in stale_products]
            db.query(CartItem).filter(CartItem.product_id.in_(stale_product_ids)).delete(synchronize_session=False)
            db.query(OrderItem).filter(OrderItem.product_id.in_(stale_product_ids)).delete(synchronize_session=False)
            db.query(Product).filter(Product.id.in_(stale_product_ids)).delete(synchronize_session=False)

        existing_products = {product.name.strip().lower(): product for product in db.query(Product).all()}

        for category_name, products in product_catalog.items():
            category = category_map.get(category_name.strip().lower())
            if category is None:
                continue

            current_count = db.query(Product).filter(Product.category_id == category.id).count()
            add_count = 5 if current_count == 0 else 2
            added = 0

            for item in products:
                item_name = item["name"].strip().lower()
                product_record = existing_products.get(item_name)

                if product_record is not None:
                    if not product_record.image_url and item.get("image_url"):
                        product_record.image_url = item["image_url"]
                    continue

                if added >= add_count:
                    break

                db.add(
                    Product(
                        name=item["name"],
                        description=item["description"],
                        image_url=item.get("image_url"),
                        price=item["price"],
                        stock=item["stock"],
                        category_id=category.id
                    )
                )
                existing_products[item_name] = Product(
                    name=item["name"],
                    description=item["description"],
                    image_url=item.get("image_url"),
                    price=item["price"],
                    stock=item["stock"],
                    category_id=category.id
                )
                added += 1

        db.commit()
    finally:
        db.close()


# Create database tables
Base.metadata.create_all(bind=engine)
ensure_product_image_column()
seed_database()


app = FastAPI(
    title="ShopSphere API",
    description="E-commerce backend API built with FastAPI and PostgreSQL",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(user_router)
app.include_router(category_router)
app.include_router(product_router)
app.include_router(cart_router)
app.include_router(order_router)