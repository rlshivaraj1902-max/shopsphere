# ShopSphere 🛒

A modern, production-ready **e-commerce backend API** built with **FastAPI**, **PostgreSQL**, and **SQLAlchemy** ORM. ShopSphere provides a complete RESTful API for managing users, products, categories, shopping carts, and orders with JWT-based authentication and role-based access control.

## 📋 Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Database Schema](#database-schema)
- [Authentication & Authorization](#authentication--authorization)
- [Testing](#testing)
- [Error Handling](#error-handling)
- [Development](#development)

---

## 🚀 Features

### 👥 User & Authentication

- **User Registration** - Create new user accounts with validation
- **User Login** - Secure login with JWT token generation
- **JWT Authentication** - Token-based authentication for secure API access
- **Current User Endpoint** - Retrieve authenticated user information
- **Protected Routes** - All endpoints secured with JWT middleware
- **Role-Based Access Control** - Admin and user role separation
- **Password Security** - Argon2 hashing for secure password storage

### 📂 Categories

- **CRUD Operations** - Create, read, update, and delete categories
- **Category Listing** - Retrieve all categories with pagination
- **Category Details** - Get detailed information by category ID
- **Admin-Only Modification** - Only admins can create/update/delete categories
- **Product Association** - Categories linked to multiple products

### 🛍️ Products

- **Complete CRUD** - Create, retrieve, update, and delete products
- **Product-Category Relationship** - Products associated with categories
- **Stock Management** - Track and manage product inventory
- **Advanced Search** - Full-text product search by name and description
- **Filtering** - Filter by category, price range (min/max), and stock availability
- **Pagination** - Efficient data pagination for large datasets
- **Product Images** - Support for product image URLs
- **Partial Updates** - Update specific product fields without full replacement

### 🛒 Shopping Cart

- **Add to Cart** - Add products to user's shopping cart
- **Retrieve Cart** - Get current user's cart with all items
- **Update Quantities** - Modify product quantities in cart
- **Remove Items** - Delete products from cart
- **Cart Persistence** - Cart data persists across sessions

### 📦 Orders & Checkout

- **Order Creation** - Convert cart to orders
- **Order Tracking** - Retrieve order history and details
- **Order Items** - Track individual items in orders
- **Order Status** - Manage order lifecycle
- **Payment Information** - Store transaction details

---

## 🛠️ Technology Stack

| Category                   | Technology               |
| -------------------------- | ------------------------ |
| **Backend Framework**      | FastAPI 0.141.1          |
| **Web Server**             | Uvicorn 0.52.1           |
| **Database**               | PostgreSQL (via psycopg) |
| **ORM**                    | SQLAlchemy 2.0.52        |
| **Data Validation**        | Pydantic 2.13.4          |
| **Authentication**         | JWT (PyJWT 2.13.0)       |
| **Password Hashing**       | Argon2 (argon2-cffi)     |
| **CORS**                   | FastAPI CORSMiddleware   |
| **Environment Management** | python-dotenv 1.2.2      |

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** - Programming language
- **PostgreSQL 12+** - Database server
- **pip** - Python package manager
- **Virtual Environment** - Recommended for dependency isolation

---

## 🔧 Installation & Setup

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd shopsphere
```

### Step 2: Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Setup Database

```bash
# Create a PostgreSQL database
createdb shopsphere

# Or use pgAdmin/psql
# CREATE DATABASE shopsphere;
```

### Step 5: Configure Environment Variables

Create a `.env` file in the root directory:

```env
# Database Configuration
DATABASE_URL=postgresql://username:password@localhost:5432/shopsphere

# JWT Configuration
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Optional: CORS Configuration
CORS_ORIGINS=["http://localhost:3000", "http://localhost:8080"]
```

---

## ⚙️ Configuration

### Environment Variables

| Variable                      | Description                  | Example                                            |
| ----------------------------- | ---------------------------- | -------------------------------------------------- |
| `DATABASE_URL`                | PostgreSQL connection string | `postgresql://user:pass@localhost:5432/shopsphere` |
| `SECRET_KEY`                  | JWT signing key              | `your-secret-key`                                  |
| `ALGORITHM`                   | JWT algorithm                | `HS256`                                            |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time        | `30`                                               |

### Database Configuration

Edit `app/database.py` to customize:

- Database connection parameters
- SQLAlchemy engine configuration
- Session management

### Security Configuration

Edit `app/security.py` to manage:

- JWT token creation and validation
- Password hashing algorithms
- Token expiration policies

---

## 🚀 Running the Application

### Development Mode (with auto-reload)

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Access API Documentation

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

## 📁 Project Structure

```
shopsphere/
├── app/
│   ├── __init__.py                 # Package initialization
│   ├── main.py                     # FastAPI app instance & setup
│   ├── auth.py                     # Authentication logic
│   ├── database.py                 # Database configuration
│   ├── security.py                 # JWT & security utilities
│   │
│   ├── models/                     # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   ├── user.py                # User model
│   │   ├── product.py             # Product model
│   │   ├── category.py            # Category model
│   │   ├── cart.py                # Cart & CartItem models
│   │   └── order.py               # Order & OrderItem models
│   │
│   ├── schemas/                    # Pydantic request/response models
│   │   ├── __init__.py
│   │   ├── user.py                # User schemas
│   │   ├── product.py             # Product schemas
│   │   ├── category.py            # Category schemas
│   │   ├── cart.py                # Cart schemas
│   │   └── order.py               # Order schemas
│   │
│   └── routers/                    # API route handlers
│       ├── __init__.py
│       ├── user.py                # User endpoints
│       ├── products.py            # Product endpoints
│       ├── category.py            # Category endpoints
│       ├── cart.py                # Cart endpoints
│       └── order.py               # Order endpoints
│
├── tests/                          # Test suite
│   └── test_products_search.py    # Product search tests
│
├── requirements.txt                # Python dependencies
├── README.md                       # This file
└── .env                           # Environment variables (create this)
```

---

## 🔌 API Endpoints

### Authentication

| Method | Endpoint          | Description       | Auth |
| ------ | ----------------- | ----------------- | ---- |
| `POST` | `/users/register` | Register new user | ❌   |
| `POST` | `/users/login`    | Login user        | ❌   |
| `GET`  | `/users/me`       | Get current user  | ✅   |

### Categories

| Method   | Endpoint           | Description         | Auth     |
| -------- | ------------------ | ------------------- | -------- |
| `GET`    | `/categories`      | List all categories | ❌       |
| `GET`    | `/categories/{id}` | Get category by ID  | ❌       |
| `POST`   | `/categories`      | Create category     | ✅ Admin |
| `PUT`    | `/categories/{id}` | Update category     | ✅ Admin |
| `DELETE` | `/categories/{id}` | Delete category     | ✅ Admin |

### Products

| Method   | Endpoint                   | Description       | Auth     |
| -------- | -------------------------- | ----------------- | -------- |
| `GET`    | `/products`                | List all products | ❌       |
| `GET`    | `/products/{id}`           | Get product by ID | ❌       |
| `GET`    | `/products/search?q=query` | Search products   | ❌       |
| `POST`   | `/products`                | Create product    | ✅ Admin |
| `PUT`    | `/products/{id}`           | Update product    | ✅ Admin |
| `PATCH`  | `/products/{id}`           | Partial update    | ✅ Admin |
| `DELETE` | `/products/{id}`           | Delete product    | ✅ Admin |

**Query Parameters**:

- `category_id` - Filter by category
- `min_price` - Minimum price filter
- `max_price` - Maximum price filter
- `skip` - Pagination offset (default: 0)
- `limit` - Items per page (default: 10)

### Shopping Cart

| Method   | Endpoint               | Description           | Auth |
| -------- | ---------------------- | --------------------- | ---- |
| `GET`    | `/cart`                | Get user's cart       | ✅   |
| `POST`   | `/cart/add`            | Add product to cart   | ✅   |
| `PUT`    | `/cart/item/{item_id}` | Update item quantity  | ✅   |
| `DELETE` | `/cart/item/{item_id}` | Remove item from cart | ✅   |

### Orders

| Method | Endpoint       | Description            | Auth |
| ------ | -------------- | ---------------------- | ---- |
| `GET`  | `/orders`      | List user's orders     | ✅   |
| `GET`  | `/orders/{id}` | Get order details      | ✅   |
| `POST` | `/orders`      | Create order from cart | ✅   |

---

## 🗄️ Database Schema

### Users Table

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR UNIQUE NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    hashed_password VARCHAR NOT NULL,
    is_admin BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Categories Table

```sql
CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR UNIQUE NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Products Table

```sql
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    stock INTEGER DEFAULT 0,
    category_id INTEGER REFERENCES categories(id),
    image_url VARCHAR,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Cart Tables

```sql
CREATE TABLE carts (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE cart_items (
    id SERIAL PRIMARY KEY,
    cart_id INTEGER REFERENCES carts(id),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Orders Tables

```sql
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    total_price DECIMAL(10, 2),
    status VARCHAR DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(id),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER NOT NULL,
    price DECIMAL(10, 2)
);
```

---

## 🔐 Authentication & Authorization

### JWT Token Flow

1. User registers/logs in with credentials
2. Server validates credentials and generates JWT token
3. Client stores token and includes in `Authorization: Bearer <token>` header
4. Server validates token on protected endpoints
5. Token expires after configured time (default: 30 minutes)

### User Roles

- **User** - Can browse products, manage cart, view orders
- **Admin** - Can manage categories, products, and view all orders

### Protected Endpoints

All endpoints requiring `✅` authentication need:

```
Authorization: Bearer <your_jwt_token>
```

### Password Security

- Passwords hashed using Argon2
- Never stored in plain text
- Salt automatically generated per password

---

## 🧪 Testing

### Run Tests

```bash
pytest tests/
```

### Run Specific Test File

```bash
pytest tests/test_products_search.py -v
```

### Test Coverage

```bash
pytest tests/ --cov=app --cov-report=html
```

Current tests include:

- Product search functionality
- Filter and pagination

---

## ⚠️ Error Handling

The API returns standard HTTP status codes:

| Status | Meaning      |
| ------ | ------------ |
| `200`  | Success      |
| `201`  | Created      |
| `400`  | Bad Request  |
| `401`  | Unauthorized |
| `403`  | Forbidden    |
| `404`  | Not Found    |
| `500`  | Server Error |

Example error response:

```json
{
  "detail": "Invalid credentials"
}
```

---

## 🔨 Development

### Code Structure Best Practices

- **Models** (`models/`) - Database schema definitions
- **Schemas** (`schemas/`) - Request/response validation
- **Routers** (`routers/`) - API endpoint handlers
- **Security** (`security.py`) - Authentication logic
- **Database** (`database.py`) - DB connection & session management

### Adding New Features

1. **Create Model** in `app/models/`
2. **Create Schema** in `app/schemas/`
3. **Create Router** in `app/routers/`
4. **Import Router** in `app/main.py`
5. **Add Tests** in `tests/`

### Code Style

- Follow PEP 8 standards
- Use type hints for all functions
- Document complex logic with docstrings

---

## 📝 Environment Variables Reference

```env
# Required
DATABASE_URL=postgresql://user:password@localhost:5432/shopsphere
SECRET_KEY=your-secret-key-here

# Optional (defaults provided)
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## 🤝 Contributing

1. Create a feature branch (`git checkout -b feature/amazing-feature`)
2. Commit your changes (`git commit -m 'Add amazing feature'`)
3. Push to the branch (`git push origin feature/amazing-feature`)
4. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🆘 Troubleshooting

### Database Connection Error

```
Check DATABASE_URL in .env file
Ensure PostgreSQL is running
Verify credentials and database exists
```

### JWT Token Invalid

```
Ensure SECRET_KEY matches between requests
Check token hasn't expired
Verify token format: Authorization: Bearer <token>
```

### CORS Issues

```
Update CORS_ORIGINS in .env
Include frontend URL in allowed origins
```

---

## 📞 Support

For issues, questions, or suggestions, please open an issue in the repository.

---

**Happy coding! 🚀**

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
