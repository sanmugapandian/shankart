# 🛒 ShanKart™ — Online Shopping Management System (Java Spring Boot)

> A complete full-stack e-commerce web application built with **Java 17 + Spring Boot 3 + H2/MySQL + Thymeleaf + Bootstrap 5**.

---

## 🖥️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend Framework** | Java 17, Spring Boot 3.2.3 |
| **Persistence / Data Access** | Spring Data JPA, Hibernate, H2 / MySQL |
| **Template Engine** | Thymeleaf (Server-Side HTML Rendering) |
| **Security** | Spring Security BCrypt Password Hashing |
| **UI Design & Styling** | Bootstrap 5.3, Font Awesome 6.4, Custom CSS |
| **Build Tool** | Apache Maven |

---

## 🚀 Quick Start (Zero Setup Required!)

### 1. Prerequisites
- **Java 17 JDK** or higher (Download from [Adoptium Temurin](https://adoptium.net/))

### 2. Run the Application
Double-click `run.bat` or run in terminal:

```bash
# Double-click run.bat in Windows Explorer
# OR run via Maven in VS Code / CMD:
mvn spring-boot:run
```

### 3. Open in Browser
- 🏠 **Storefront**: [http://localhost:5000](http://localhost:5000)
- 🔐 **Admin Panel**: [http://localhost:5000/admin/login](http://localhost:5000/admin/login)
- 🗄️ **H2 Console**: [http://localhost:5000/h2-console](http://localhost:5000/h2-console)

---

## 🔑 Default Credentials

| Role | Email | Password |
|------|-------|----------|
| **Admin** | `admin@shankart.com` | `admin123` |
| **User** | Register at `/register` | *(your choice)* |

---

## 🎟️ Active Coupon Codes

| Coupon Code | Discount |
|-------------|----------|
| `SHANKART10` | 10% OFF Subtotal |
| `WELCOME200` | ₹200 Flat Instant Discount |

---

## 📁 Project Structure

```
online-shopping-management-system/
│
├── pom.xml                          ← Maven build configuration
├── run.bat                          ← Automatic startup script
├── database.sql                     ← Database schema & initial data script
│
├── src/main/java/com/shankart/
│   ├── ShanKartApplication.java     ← Main entry point & Data Seeder
│   ├── model/                       ← JPA Entities
│   │   ├── User.java
│   │   ├── Admin.java
│   │   ├── Category.java
│   │   ├── Product.java
│   │   ├── CartItem.java
│   │   ├── WishlistItem.java
│   │   ├── Order.java
│   │   └── OrderItem.java
│   ├── repository/                  ← Spring Data JPA Repositories
│   │   ├── UserRepository.java
│   │   ├── ProductRepository.java
│   │   ├── CartRepository.java
│   │   ├── WishlistRepository.java
│   │   ├── OrderRepository.java
│   │   └── ...
│   └── controller/                  ← Spring MVC Controllers
│       ├── HomeController.java
│       ├── ProductController.java
│       ├── CartController.java
│       ├── PaymentController.java
│       ├── OrderController.java
│       ├── UserController.java
│       ├── WishlistController.java
│       └── AdminController.java
│
└── src/main/resources/
    ├── application.properties       ← App configuration & database connection
    ├── static/
    │   ├── css/style.css
    │   └── js/script.js
    └── templates/                   ← Thymeleaf HTML views
        ├── index.html               ← Home page
        ├── products.html            ← Shop catalog with search & filters
        ├── product-detail.html      ← Product detail view & Buy Now
        ├── cart.html                ← Interactive shopping cart
        ├── payment.html             ← Multi-channel Payment Gateway
        ├── checkout-success.html    ← Order receipt page
        ├── orders.html              ← Customer order history
        ├── profile.html             ← Customer profile management
        ├── wishlist.html            ← Saved products
        ├── login.html               ← User sign-in
        ├── register.html            ← User registration
        ├── admin-login.html         ← Admin sign-in
        ├── admin-dashboard.html     ← Admin analytical dashboard
        ├── admin-products.html      ← Product CRUD management
        ├── admin-orders.html        ← Order status management
        └── admin-users.html         ← Customer list
```

---

## 🛍️ Features Summary

### Customer Features
- **Account Management**: User registration, login, profile edit, and password change with BCrypt encryption.
- **Product Storefront**: Browse categories, search by keyword, filter by category, and sort by price/name.
- **Shopping Cart & Wishlist**: Add/remove items dynamically with live cart counter and AJAX updates.
- **Coupon System**: Instant coupon code validation and subtotal discount computation.
- **Payment Gateway**: Supports Credit/Debit Cards, UPI/QR Code, Net Banking, and Cash on Delivery.
- **Order Tracking**: Detailed order history with cancellation support for confirmed orders.

### Admin Features
- **Analytics Dashboard**: Live overview of total products, registered users, orders count, and revenue metrics.
- **Product Management**: Full CRUD operations (Add, Edit, Delete, update stock, pricing, and badges).
- **Order Processing**: Real-time status updates (Pending → Confirmed → Shipped → Delivered / Cancelled).
- **Customer Directory**: View all registered customers.

---

## 🛠️ Database Configuration Options

By default, the project uses a zero-config embedded H2 file database (`database/online_shopping_db`).

To switch to **MySQL**:
1. Open `src/main/resources/application.properties`
2. Change the configuration to:
```properties
spring.datasource.url=jdbc:mysql://localhost:3306/online_shopping_db?createDatabaseIfNotExist=true&useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=UTC
spring.datasource.username=root
spring.datasource.password=YOUR_PASSWORD
spring.datasource.driver-class-name=com.mysql.cj.jdbc.Driver
spring.jpa.database-platform=org.hibernate.dialect.MySQLDialect
```

---

*ShanKart™ Java Spring Boot Mini Project*
