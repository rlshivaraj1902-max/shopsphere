# ShopSphere 🛒

ShopSphere is a backend e-commerce API built with **FastAPI**, **PostgreSQL**, and **SQLAlchemy**.

The project provides user authentication, product and category management, shopping cart functionality, checkout, order management, stock handling, search/filtering, and admin authorization.

---

## 🚀 Features

### User & Authentication

- User registration
- User login
- JWT authentication
- Current-user endpoint
- Protected routes
- Role-based authorization
- Admin authentication

### Categories

- Create category
- Get all categories
- Get category by ID
- Update category
- Delete category
- Admin-only modification

### Products

- Create product
- Get all products
- Get product by ID
- Update product
- Partial product update
- Delete product
- Product ↔ Category relationship
- Stock management
- Product search
- Category filtering
- Minimum price filtering
- Maximum price filtering
- Pagination

### Shopping Cart

- Add product to cart
- Get current user's cart
- Update cart item quantity
- Remove cart item
- Cart ↔ CartItem relationship
- Product stock validation

### Checkout

- Checkout current cart
- Create permanent order
- Create order items
- Calculate total amount
- Reduce product stock
- Clear cart after successful checkout
- Prevent checkout when stock is insufficient

### Orders

- Get user's orders
- Get order details
- Order items
- Order total
- Order status
- Admin order management
- Update order status
- View all orders as admin

### Database

- PostgreSQL
- SQLAlchemy ORM
- Model relationships
- Database session management

### API Documentation

FastAPI automatically provides:

- Swagger UI
- OpenAPI documentation
- ReDoc

---

# 🛠️ Tech Stack

| Technology    | Purpose               |
| ------------- | --------------------- |
| Python        | Programming language  |
| FastAPI       | Backend API framework |
| PostgreSQL    | Relational database   |
| SQLAlchemy    | ORM                   |
| Pydantic      | Data validation       |
| PyJWT         | JWT authentication    |
| pwdlib        | Password hashing      |
| Uvicorn       | ASGI server           |
| python-dotenv | Environment variables |

---

# 📁 Project Structure

```text
shopsphere/
│
├── app/
│   │
│   ├── auth.py
│   ├── database.py
│   ├── main.py
│   ├── security.py
│   ├── __init__.py
│   │
│   ├── models/
│   │   ├── cart.py
│   │   ├── category.py
│   │   ├── order.py
│   │   ├── product.py
│   │   ├── user.py
│   │   └── __init__.py
│   │
│   ├── routers/
│   │   ├── cart.py
│   │   ├── category.py
│   │   ├── order.py
│   │   ├── products.py
│   │   └── user.py
│   │
│   └── schemas/
│       ├── cart.py
│       ├── category.py
│       ├── order.py
│       ├── product.py
│       └── user.py
│
├── .env
├── README.md
└── venv/
```

---

---

🔐 Authentication

ShopSphere uses JWT Bearer authentication.

After successful login, the API returns:

{
"access_token": "your-jwt-token",
"token_type": "bearer"
}

Protected endpoints require:

Authorization: Bearer <token>

The JWT contains the user's ID and an expiration time.

---

👤 User Flow

Register
↓
Login
↓
Receive JWT
↓
Send JWT with protected requests
↓
FastAPI validates token
↓
Current user identified

---

🛍️ Shopping Flow

Register/Login
↓
Browse Products
↓
Search / Filter
↓
Add Product to Cart
↓
Update Cart
↓
Checkout
↓
Create Order
↓
Create Order Items
↓
Reduce Stock
↓
Clear Cart
↓
Order Created
↓
Admin Updates Order Status

---

📦 Order Status

Orders support the following statuses:

pending
confirmed
shipped
delivered
cancelled

---

🔎 Product Search & Filtering

Products can be searched and filtered using query parameters.

Examples:

GET /products/?search=laptop
GET /products/?category_id=2
GET /products/?min_price=1000
GET /products/?max_price=50000

Parameters can also be combined:

GET /products/?search=laptop&category_id=2&min_price=10000&max_price=80000

---

Pagination is supported using:

skip
limit

Example:

GET /products/?skip=0&limit=10

---

▶️ Running the Project

1. Clone the repository

git clone <your-repository-url>
cd shopsphere
=================================================

2. Create a virtual environment

# python -m venv venv

================================================================
3. Activate the virtual environment

Windows PowerShell
venv\Scripts\Activate.ps1
=========================================================
4. Install dependencies
pip install -r requirements.txt
====================================================
 5. Configure environment variables

Create a .env file in the project root:

DATABASE_URL=your-postgresql-database-url
SECRET_KEY=your-secret-key

# Do not commit .env to Git.

==================================================== 6. Start the server
uvicorn app.main:app --reload

The API will be available at:

# http://127.0.0.1:8000

=====================================================================

📚 API Documentation

After starting the server:

Swagger UI
http://127.0.0.1:8000/docs
ReDoc
http://127.0.0.1:8000/redoc

# Swagger UI can be used to test the API endpoints directly.

===========================================================================

🔑 Main API Endpoints

Users

POST /users/register
POST /users/login
GET /users/me

Categories

POST /categories/
GET /categories/
GET /categories/{category_id}
PUT /categories/{category_id}
DELETE /categories/{category_id}

Products

POST /products/
GET /products/
GET /products/{product_id}
PUT /products/{product_id}
PATCH /products/{product_id}
DELETE /products/{product_id}

Cart

POST /cart/
GET /cart/
PUT /cart/{item_id}
DELETE /cart/{item_id}

Orders

GET /orders/
POST /orders/checkout
GET /orders/{order_id}
PUT /orders/{order_id}/status
GET /orders/admin/all
=======================================================

🛡️ Authorization

ShopSphere uses role-based authorization.

Regular users can:

View products
View categories
Manage their own cart
Checkout
View their own orders

Administrators can additionally:

Create products
Update products
Delete products
Create categories
Update categories
Delete categories
View all orders
Update order status
==============================================================================

🗄️ Database Models

The main database models are:

User
│
├── Cart
│ └── CartItem
│ └── Product
│
└── Order
└── OrderItem
└── Product

Category
│
└── Product

# The relationships allow ShopSphere to represent the complete e-commerce purchase flow.

==============================================================================

🔒 Security

Passwords are hashed, not stored as plain text.

JWT is used for authentication.

Protected endpoints use dependency-based authentication:

get_current_user()

Administrative endpoints use:

get_current_admin()

# Sensitive configuration such as the database URL and JWT secret is stored in environment variables.

=========================================================================

🧪 Testing

The API has been tested through FastAPI Swagger/OpenAPI.

Tested functionality includes:

User registration
User login
JWT authentication
Protected endpoints
Admin authorization
Category CRUD
Product CRUD
Product search/filter
Cart operations
Checkout
Stock validation
Order creation
Order details
Order status updates
Admin order access
================================================================================

🎯 Project Status

User Authentication ✅
JWT Authentication ✅
Authorization ✅
Categories ✅
Products ✅
Search & Filtering ✅
Cart ✅
Checkout ✅
Orders ✅
Order Status ✅
Stock Handling ✅
Admin Features ✅
PostgreSQL ✅
Swagger/OpenAPI ✅
Integration Testing ✅
Documentation ✅
ShopSphere Backend: Complete ✅
================================================================================
👨‍💻 Author

Shiva

ShopSphere — E-commerce Backend API

## One thing before we call the project finished

Your README mentions:

```text
requirements.txt

but your tree app /F only showed the app directory, so we haven't confirmed that file exists.

Run this from:

PS E:\shopsphere>
dir

and send me the output.

We're checking the root project files now—not changing your application code. After that, we'll make sure your project is properly prepared for GitHub/portfolio use.
```
