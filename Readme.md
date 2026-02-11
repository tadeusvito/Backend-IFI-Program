# Flask REST API – User, Product, Order

This project is a simple REST API built using **Flask** as part of a Backend Developer Intern take-home test.  
The API provides authentication using JWT with **Role-Based Access Control (RBAC)** and CRUD functionality for **User**, **Product**, and **Order** resources.

---

## 🚀 Tech Stack

- Python 3
- Flask
- Flask SQLAlchemy
- Flask JWT Extended
- Marshmallow (input validation)
- SQLite (database)

---

## 🔑 Role-Based Access Control

This application implements two user roles:

### **Admin Role**
- Full CRUD access to **Products**
- View all **Orders** from all users
- Full CRUD access to **User** accounts
- ❌ Cannot create, update, or delete orders

### **User Role**
- View **Products** (same as public access)
- Full CRUD access to their own **Orders**
- ❌ Cannot manage products
- ❌ Cannot manage other users

---

## 📋 API Endpoints Summary

| Category | Method | Endpoint | Admin | User | Public |
|----------|--------|----------|-------|------|--------|
| **Auth** | POST | `/auth/register` | ✅ | ✅ | ✅ |
| **Auth** | POST | `/auth/login` | ✅ | ✅ | ✅ |
| **Users** | GET | `/users` | ✅ | ❌ | ❌ |
| **Users** | GET | `/users/{id}` | ✅ | ❌ | ❌ |
| **Users** | PUT | `/users/{id}` | ✅ | ❌ | ❌ |
| **Users** | DELETE | `/users/{id}` | ✅ | ❌ | ❌ |
| **Products** | POST | `/products` | ✅ | ❌ | ❌ |
| **Products** | GET | `/products` | ✅ | ✅ | ✅ |
| **Products** | PUT | `/products/{id}` | ✅ | ❌ | ❌ |
| **Products** | DELETE | `/products/{id}` | ✅ | ❌ | ❌ |
| **Orders** | POST | `/orders` | ❌ | ✅ | ❌ |
| **Orders** | GET | `/orders` | ❌ | ✅ | ❌ |
| **Orders** | GET | `/orders/{id}` | ❌ | ✅ | ❌ |
| **Orders** | PUT | `/orders/{id}` | ❌ | ✅ | ❌ |
| **Orders** | DELETE | `/orders/{id}` | ❌ | ✅ | ❌ |
| **Orders** | GET | `/admin/orders` | ✅ | ❌ | ❌ |

---

## � Database Schema

### **User Table**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | Integer | Primary Key | Unique identifier for the user |
| `username` | String(80) | Not Null | Username for login |
| `email` | String(120) | Unique, Not Null | Email address (unique) |
| `password_hash` | String(255) | Not Null | Hashed password |
| `role` | String(20) | Not Null, Default: 'user' | User role (admin or user) |

### **Product Table**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | Integer | Primary Key | Unique identifier for the product |
| `name` | String(100) | Not Null | Product name |
| `price` | Float | Not Null | Product price |
| `stock` | Integer | Not Null | Available stock quantity |

### **Order Table**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | Integer | Primary Key | Unique identifier for the order |
| `user_id` | Integer | Foreign Key (users.id), Not Null | Reference to the user who placed the order |
| `product_id` | Integer | Foreign Key (products.id), Not Null | Reference to the ordered product |
| `quantity` | Integer | Not Null | Number of items ordered |
| `total_price` | Float | Not Null | Total price of the order |

---

## �📁 Project Structure

```
app/
├── app.py
├── config.py
├── extensions.py
├── app.db
├── models/
│   ├── user.py
│   ├── product.py
│   └── order.py
├── routes/
│   ├── auth.py
│   ├── user.py
│   ├── product.py
│   └── order.py
├── schemas/
│   ├── user_schema.py
│   ├── product_schema.py
│   └── order_schema.py
└── middleware/
    └── auth.py
```

---

## ⚙️ Setup & Installation

### 1. Clone Repository

```bash
git clone <repository-url>
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

**Activate:**

**Windows:**
```bash
venv\Scripts\activate
```

**Mac / Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Application

From the project root directory:

**Windows:**
```bash
set FLASK_APP=app.app
flask run
```

**Mac / Linux:**
```bash
export FLASK_APP=app.app
flask run
```

Application will run at: `http://127.0.0.1:5000`

---

## 🎯 Quick Start Guide

### Scenario 1: Admin Workflow
```bash
# 1. Register as admin
POST /auth/register
{
  "username": "admin",
  "email": "admin@mail.com",
  "password": "admin123",
  "role": "admin"
}

# 2. Login
POST /auth/login
{
  "email": "admin@mail.com",
  "password": "admin123"
}
# Copy the access_token

# 3. Create products (use Bearer Token)
POST /products
{
  "name": "Laptop Gaming",
  "price": 15000000,
  "stock": 10
}

# 4. View all orders from users
GET /admin/orders

# 5. Manage users
GET /users
PUT /users/2
DELETE /users/3
```

### Scenario 2: User Workflow
```bash
# 1. Register as user
POST /auth/register
{
  "username": "customer1",
  "email": "customer@mail.com",
  "password": "pass123"
}

# 2. Login
POST /auth/login
{
  "email": "customer@mail.com",
  "password": "pass123"
}
# Copy the access_token

# 3. View available products (public access - no token needed)
GET /products

# 4. Create order (use Bearer Token)
POST /orders
{
  "product_id": 1,
  "quantity": 2
}

# 5. View own orders
GET /orders

# 6. Update order
PUT /orders/1
{
  "quantity": 3
}

# 7. Delete order
DELETE /orders/1
```

---

## 🔐 Authentication (JWT)

### Register User

**POST** `/auth/register`

**Register as User (default):**
```json
{
  "username": "testuser",
  "email": "user@mail.com",
  "password": "password123"
}
```

**Register as Admin:**
```json
{
  "username": "admin",
  "email": "admin@mail.com",
  "password": "admin123",
  "role": "admin"
}
```

### Login

**POST** `/auth/login`

```json
{
  "email": "user@mail.com",
  "password": "password123"
}
```

**Response:**

```json
{
  "access_token": "<JWT_TOKEN>"
}
```

Use this token as Bearer Token for protected endpoints.

---

## 👤 User Endpoints (Admin Only)

| Method | Endpoint | Description | Role Required |
|--------|----------|-------------|---------------|
| GET | `/users` | Get all users | 🔴 Admin |
| GET | `/users/{id}` | Get user by id | 🔴 Admin |
| PUT | `/users/{id}` | Update user (including role) | 🔴 Admin |
| DELETE | `/users/{id}` | Delete user | 🔴 Admin |

**Example update user (change role):**
```json
{
  "username": "updated_username",
  "email": "new@email.com",
  "role": "admin",
  "password": "newpassword123"
}
```

---

## 📦 Product Endpoints

| Method | Endpoint | Description | Role Required |
|--------|----------|-------------|---------------|
| POST | `/products` | Create product | 🔴 Admin |
| GET | `/products` | Get all products | ⚪ Public |
| PUT | `/products/{id}` | Update product | 🔴 Admin |
| DELETE | `/products/{id}` | Delete product | 🔴 Admin |

**Example create product (Admin only):**

```json
{
  "name": "Laptop",
  "price": 15000000,
  "stock": 5
}
```

**Example update product (Admin only):**
```json
{
  "name": "Gaming Laptop",
  "price": 18000000,
  "stock": 3
}
```

---

## 🛒 Order Endpoints

### User Order Management

| Method | Endpoint | Description | Role Required |
|--------|----------|-------------|---------------|
| POST | `/orders` | Create order | 🟢 User |
| GET | `/orders` | Get own orders | 🟢 User |
| GET | `/orders/{id}` | Get own order detail | 🟢 User |
| PUT | `/orders/{id}` | Update own order quantity | 🟢 User |
| DELETE | `/orders/{id}` | Delete own order | 🟢 User |

**Example create order (User only):**

```json
{
  "product_id": 1,
  "quantity": 2
}
```

**Example update order quantity (User only):**
```json
{
  "quantity": 5
}
```

**Order logic:**

- User taken from JWT token
- Stock validated and updated automatically
- Total price calculated automatically
- Users can only manage their own orders
- Admins cannot create, update, or delete orders

### Admin Order Management

| Method | Endpoint | Description | Role Required |
|--------|----------|-------------|---------------|
| GET | `/admin/orders` | View all orders from all users | 🔴 Admin |

**Response includes:**
- Order ID
- User ID and Username
- Product ID and Product Name
- Quantity and Total Price

---

## 🧪 API Testing

All endpoints were tested using Postman:

### Testing as User:
1. Register as user (without role field)
2. Login to get JWT token
3. Use Bearer Token for protected endpoints
4. Test viewing products
5. Test CRUD operations for own orders
6. Verify cannot access admin endpoints (products CRUD, user management)

### Testing as Admin:
1. Register as admin (with `"role": "admin"`)
2. Login to get JWT token
3. Use Bearer Token for protected endpoints
4. Test CRUD operations for products
5. Test viewing all orders via `/admin/orders`
6. Test user management (CRUD users)
7. Verify cannot create/update/delete orders

---

## 📌 Notes

- SQLite is used for simplicity and local development
- Database path is configured using absolute path to prevent reset
- Passwords are stored in hashed format
- Only non-sensitive user data is exposed via API
- **Role-Based Access Control (RBAC)** implemented:
  - Admin: Manages products and users, views all orders
  - User: Views products, manages own orders
- JWT tokens are required for all protected endpoints
- Unauthorized access returns `403 Forbidden`
- Invalid credentials return `401 Unauthorized`

---

## ⚠️ Common Error Responses

### 400 Bad Request
```json
{
  "message": "Email already registered"
}
```

### 401 Unauthorized
```json
{
  "message": "User not found"
}
```
```json
{
  "message": "Password incorrect"
}
```

### 403 Forbidden
```json
{
  "message": "Admin access required"
}
```
```json
{
  "message": "Admins cannot create orders"
}
```

### 404 Not Found
```json
{
  "message": "Product not found"
}
```
```json
{
  "message": "Order not found"
}
```

---

## 🔒 Security Features

- Password hashing using Werkzeug
- JWT-based authentication
- Role-based authorization
- Protected endpoints with decorators (`@require_user`, `@require_admin`)
- User can only access their own orders
- Admin separated from regular user operations

