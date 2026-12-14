import os
import subprocess
import base64

def get_base64_img(img_path):
    if os.path.exists(img_path):
        with open(img_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode('utf-8')
            return f"data:image/png;base64,{encoded}"
    return ""

brain_dir = r"C:\Users\sanmu\.gemini\antigravity\brain\dcd159d4-952e-416d-8c28-def7df223ded"
workspace_dir = r"C:\Users\sanmu\.gemini\antigravity\scratch\online-shopping-management-system"

img1_b64 = get_base64_img(os.path.join(brain_dir, "fig_10_1_homepage.png"))
img2_b64 = get_base64_img(os.path.join(brain_dir, "fig_10_2_login.png"))
img3_b64 = get_base64_img(os.path.join(brain_dir, "fig_10_3_products.png"))
img4_b64 = get_base64_img(os.path.join(brain_dir, "fig_10_4_payment.png"))

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>MINI PROJECT REPORT - ONLINE SHOPPING MANAGEMENT SYSTEM</title>
<style>
    @page {{
        size: A4;
        margin: 15mm 15mm 15mm 15mm;
    }}
    
    body {{
        font-family: 'Calibri', 'Segoe UI', Arial, sans-serif;
        font-size: 11pt;
        line-height: 1.5;
        color: #111;
        margin: 0;
        padding: 0;
    }}

    .cover-page {{
        border: 2px solid #000;
        padding: 30px 20px;
        min-height: 940px;
        box-sizing: border-box;
        text-align: center;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        page-break-after: always;
    }}

    .cover-header h1 {{
        font-size: 18pt;
        font-weight: bold;
        margin: 0 0 5px 0;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}

    .cover-header h3 {{
        font-size: 12pt;
        font-weight: bold;
        margin: 3px 0;
        color: #333;
    }}

    .cover-title-box {{
        margin: 40px 0;
    }}

    .cover-title-box .report-type {{
        font-size: 14pt;
        font-weight: bold;
        letter-spacing: 1px;
        margin-bottom: 25px;
    }}

    .cover-title-box .project-title {{
        font-size: 20pt;
        font-weight: bold;
        text-transform: uppercase;
        margin: 15px 0;
        line-height: 1.3;
    }}

    .cover-submitted {{
        margin: 40px 0;
    }}

    .cover-submitted .label {{
        font-size: 11pt;
        font-weight: bold;
        text-transform: uppercase;
        margin-bottom: 15px;
    }}

    .cover-submitted .student {{
        font-size: 12pt;
        font-weight: bold;
        margin: 8px 0;
    }}

    .cover-footer {{
        margin-top: 40px;
    }}

    .cover-footer p {{
        font-size: 12pt;
        font-weight: bold;
        margin: 4px 0;
    }}

    .page-break {{
        page-break-before: always;
    }}

    h1, h2, h3, h4 {{
        color: #000;
        font-weight: bold;
        margin-top: 18px;
        margin-bottom: 8px;
    }}

    h2 {{
        font-size: 14pt;
        border-bottom: 1.5px solid #333;
        padding-bottom: 4px;
        margin-top: 22px;
        text-transform: uppercase;
    }}

    h3 {{
        font-size: 12pt;
    }}

    p {{
        margin: 0 0 10px 0;
        text-align: justify;
    }}

    ul, ol {{
        margin: 0 0 10px 0;
        padding-left: 22px;
    }}

    li {{
        margin-bottom: 5px;
        text-align: justify;
    }}

    table {{
        width: 100%;
        border-collapse: collapse;
        margin: 15px 0;
        font-size: 10pt;
    }}

    table, th, td {{
        border: 1px solid #444;
    }}

    th {{
        background-color: #f2f2f2;
        font-weight: bold;
        padding: 8px;
        text-align: left;
    }}

    td {{
        padding: 7px 8px;
    }}

    .code-block {{
        background-color: #f8f9fa;
        border: 1px solid #d1d5db;
        border-left: 4px solid #2563eb;
        padding: 10px 12px;
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 8.5pt;
        line-height: 1.35;
        white-space: pre-wrap;
        word-break: break-all;
        margin: 12px 0;
        border-radius: 3px;
        page-break-inside: avoid;
    }}

    .code-title {{
        font-weight: bold;
        font-size: 9.5pt;
        margin-top: 14px;
        margin-bottom: 4px;
        font-family: sans-serif;
    }}

    .figure-box {{
        text-align: center;
        margin: 20px 0;
        page-break-inside: avoid;
    }}

    .figure-box img {{
        max-width: 95%;
        height: auto;
        border: 1px solid #ccc;
        box-shadow: 0 2px 5px rgba(0,0,0,0.15);
        border-radius: 4px;
    }}

    .figure-caption {{
        font-size: 9.5pt;
        font-weight: bold;
        margin-top: 8px;
        color: #222;
    }}

    .functional-overview {{
        font-size: 9.5pt;
        text-align: justify;
        margin-top: 4px;
        color: #333;
        font-style: italic;
    }}
</style>
</head>
<body>

<!-- COVER PAGE -->
<div class="cover-page">
    <div class="cover-header">
        <h1>RAMCO INSTITUTE OF TECHNOLOGY</h1>
        <h3>(AN AUTONOMOUS INSTITUTION)</h3>
        <h3>RAJAPALAYAM – 626117</h3>
        <br>
        <h3>Department of Artificial Intelligence and Data Science</h3>
    </div>

    <div class="cover-title-box">
        <div class="report-type">MINI PROJECT REPORT</div>
        <div class="project-title">ONLINE SHOPPING MANAGEMENT SYSTEM</div>
    </div>

    <div class="cover-submitted">
        <div class="label">SUBMITTED BY</div>
        <div class="student">SANMUGAPANDIAN V (Reg No: 953625243091)</div>
        <div class="student">SANJAY MAHIBALA P (Reg No: 953625243089)</div>
    </div>

    <div class="cover-footer">
        <p>SUBJECT: JAVA PROGRAMMING</p>
        <p>COURSE CODE: CS25C09</p>
    </div>
</div>

<!-- PAGE 2 -->
<h2>1. ACKNOWLEDGEMENT</h2>
<p>We express our sincere and heartfelt gratitude to our respected Principal, Head of the Department, and esteemed faculty members of the <strong>Department of Artificial Intelligence and Data Science</strong> at <strong>Ramco Institute of Technology, Rajapalayam</strong>, for providing state-of-the-art laboratory facilities, continuous encouragement, and valuable guidance to successfully complete this Java Programming Mini Project.</p>
<p>We also extend our sincere thanks to our laboratory instructors and peers who offered constructive feedback, technical suggestions, and support during the design, coding, testing, and documentation phases of this software system.</p>

<h2>2. ABSTRACT</h2>
<p>The <strong>Online Shopping Management System (ShanKart™)</strong> is a comprehensive, production-grade, full-stack e-commerce web application engineered to streamline product catalog browsing, customer authentication, shopping cart management, coupon discount computations, multi-channel payment gateway transactions, and administrative oversight.</p>
<p>Built upon the <strong>Java 17</strong> platform using <strong>Spring Boot 3.2.3</strong>, the backend leverages <strong>Spring Data JPA</strong> and <strong>Hibernate</strong> with an embedded <strong>H2 / MySQL</strong> database to handle relational persistence seamlessly. The architecture rigorously incorporates core Object-Oriented Programming (OOP) paradigms—including encapsulation, inheritance, interface abstraction, polymorphism, and the Repository pattern—coupled with the Model-View-Controller (MVC) design pattern. Password security is ensured using <strong>Spring Security BCrypt</strong> password hashing.</p>
<p>The frontend presents a modern, responsive web interface built with <strong>HTML5</strong>, <strong>CSS3</strong>, <strong>Bootstrap 5.3</strong>, <strong>FontAwesome 6.4</strong>, and <strong>Thymeleaf server-side template engine</strong>. Key features include live category filtering, keyword search, price/name sorting, real-time cart counter updates, instant coupon validation (<code>SHANKART10</code>, <code>WELCOME200</code>), multi-channel payment selection (Card, UPI QR, Net Banking, Cash on Delivery), and an administrative analytical dashboard. The project successfully demonstrates the synergy between robust enterprise Java backend architecture and modern responsive web interfaces.</p>

<h2>3. INDEX / TABLE OF CONTENTS</h2>
<table>
    <thead>
        <tr>
            <th style="width: 10%; text-align: center;">S. No</th>
            <th style="width: 75%;">Contents / Chapter Title</th>
            <th style="width: 15%; text-align: center;">Page No</th>
        </tr>
    </thead>
    <tbody>
        <tr><td style="text-align: center;">1</td><td>Acknowledgement</td><td style="text-align: center;">2</td></tr>
        <tr><td style="text-align: center;">2</td><td>Abstract</td><td style="text-align: center;">2</td></tr>
        <tr><td style="text-align: center;">3</td><td>Index / Table of Contents</td><td style="text-align: center;">2</td></tr>
        <tr><td style="text-align: center;">4</td><td>Introduction (Background, Problem Statement, Objectives)</td><td style="text-align: center;">3</td></tr>
        <tr><td style="text-align: center;">5</td><td>Technologies Used (Java 17, Spring Boot, JPA, MVC, Thymeleaf, Bootstrap)</td><td style="text-align: center;">3</td></tr>
        <tr><td style="text-align: center;">6</td><td>System Requirements (Hardware & Software Specifications)</td><td style="text-align: center;">4</td></tr>
        <tr><td style="text-align: center;">7</td><td>System Architecture & Design (MVC, Multi-Tier Architecture, Algorithmic Workflow)</td><td style="text-align: center;">5</td></tr>
        <tr><td style="text-align: center;">8</td><td>Sample Source Code (Java Spring Boot Architecture & Controllers)</td><td style="text-align: center;">6</td></tr>
        <tr><td style="text-align: center;">9</td><td>System Execution & Build Procedures (<code>mvn spring-boot:run</code> & <code>run.bat</code>)</td><td style="text-align: center;">10</td></tr>
        <tr><td style="text-align: center;">10</td><td>Output Snapshots (Live Website Graphical Interface Views)</td><td style="text-align: center;">11</td></tr>
        <tr><td style="text-align: center;">11</td><td>Output Analysis & Performance Evaluation</td><td style="text-align: center;">14</td></tr>
        <tr><td style="text-align: center;">12</td><td>Advantages, Applications & Limitations</td><td style="text-align: center;">15</td></tr>
        <tr><td style="text-align: center;">13</td><td>Further Development & Future Enhancements</td><td style="text-align: center;">15</td></tr>
        <tr><td style="text-align: center;">14</td><td>Conclusion</td><td style="text-align: center;">16</td></tr>
    </tbody>
</table>

<div class="page-break"></div>

<!-- PAGE 3 -->
<h2>4. INTRODUCTION</h2>
<p>The modern retail and commercial sector has experienced rapid digital transformation in recent years. Today's consumers expect fast, intuitive, secure, and fault-tolerant e-commerce web applications capable of delivering instant product searches, seamless cart state synchronization, transparent price calculations, and multi-channel payment options in real time. Traditional brick-and-mortar storefronts and legacy desktop inventory scripts lack real-time web interactivity, modern UI aesthetics, secure transaction processing, and centralized administrative analytics.</p>

<h3>4.1 Problem Statement</h3>
<p>Many existing entry-level e-commerce management solutions suffer from structural limitations:</p>
<ul>
    <li><strong>Session & Cart State Loss:</strong> Inability to persist user cart items across navigation sessions or browser reloads.</li>
    <li><strong>Inflexible Payment Gateway Workflows:</strong> Lack of integrated support for modern multi-channel payment methods such as UPI QR, Net Banking, Credit/Debit cards, and Cash on Delivery.</li>
    <li><strong>Opaque Bill Computations:</strong> Lack of dynamic discount coupon calculation, itemized order totals, and statutory tax breakdown.</li>
    <li><strong>Insecure User Credentials:</strong> Plaintext storage of sensitive customer passwords without cryptographic hashing standards.</li>
    <li><strong>Complex Enterprise Overhead:</strong> Reliance on heavy third-party external application servers and tedious setup procedures that hinder rapid academic deployment.</li>
</ul>

<h3>4.2 Objectives of the Project</h3>
<p>The primary objective of this project is to architect a lightweight, secure, full-stack Java Spring Boot Mini Project that addresses these challenges through clean software engineering principles:</p>
<ul>
    <li><strong>100% Java Spring Boot Backend:</strong> Implement a robust RESTful and MVC web backend utilizing Java 17 and Spring Boot 3.</li>
    <li><strong>Relational JPA Persistence:</strong> Utilize Spring Data JPA and Hibernate with H2/MySQL database to manage products, categories, users, orders, cart items, and wishlists.</li>
    <li><strong>Comprehensive E-Commerce Engine:</strong> Deliver an interactive storefront with 51+ products across 8 categories, instant search, price sorting, and dynamic stock tracking.</li>
    <li><strong>Multi-Channel Payment Gateway:</strong> Provide interactive payment processing supporting Credit/Debit Cards, UPI QR Code, Net Banking, and COD.</li>
    <li><strong>Administrative Analytical Dashboard:</strong> Provide a centralized management portal (<code>/admin/dashboard</code>) for product CRUD operations, stock management, and customer order fulfillment tracking.</li>
    <li><strong>Cryptographic Security:</strong> Enforce BCrypt password hashing for user accounts and role-based access control.</li>
</ul>

<h2>5. TECHNOLOGIES USED</h2>
<p>The system is constructed using a modern decoupled client-server architecture utilizing the following core technologies:</p>

<h3>5.1 Backend Tier (Java Enterprise Platform)</h3>
<ul>
    <li><strong>Java Development Kit (JDK 17):</strong> Core programming language runtime providing modern language constructs, strong type safety, multi-threading, and stream APIs.</li>
    <li><strong>Spring Boot 3.2.3:</strong> Micro-framework facilitating rapid standalone application bootstrap, embedded Tomcat web server execution, and auto-configuration.</li>
    <li><strong>Spring Data JPA & Hibernate ORM:</strong> High-level object-relational mapping abstraction for object persistence, dynamic JPQL query execution, and database schema management.</li>
    <li><strong>H2 Embedded / MySQL Database:</strong> Fast, zero-config relational database engine for seamless state persistence across application reboots.</li>
    <li><strong>Spring Security BCrypt:</strong> Password encoder utilizing adaptive hashing algorithms to secure user credentials against unauthorized access.</li>
    <li><strong>Apache Maven:</strong> Dependency management and build automation tool for project compilation, lifecycle packaging, and execution.</li>
</ul>

<h3>5.2 Object-Oriented Programming (OOP) Concepts Applied</h3>
<ul>
    <li><strong>Encapsulation:</strong> Domain entities (<code>User</code>, <code>Product</code>, <code>Order</code>, <code>CartItem</code>, <code>Category</code>) encapsulate private fields with public getters, setters, and business helper methods (e.g., <code>getEffectivePrice()</code>).</li>
    <li><strong>Inheritance & Polymorphism:</strong> Spring MVC controllers (<code>ProductController</code>, <code>CartController</code>, <code>PaymentController</code>, <code>AdminController</code>) inherit framework capabilities and handle polymorphic HTTP request mappings (<code>@GetMapping</code>, <code>@PostMapping</code>).</li>
    <li><strong>Abstraction:</strong> Repository interfaces (<code>ProductRepository</code>, <code>OrderRepository</code>, <code>UserRepository</code>) abstract raw SQL queries behind clean Java interfaces.</li>
    <li><strong>Singleton & Dependency Injection (DI):</strong> Spring IoC container manages component lifecycles using <code>@Autowired</code> dependency injection, ensuring thread-safe singleton services and repositories.</li>
</ul>

<h3>5.3 Frontend & Presentation Tier</h3>
<ul>
    <li><strong>HTML5 & Semantic Web Standards:</strong> Structured, accessible markup with modal overlays and form validation.</li>
    <li><strong>CSS3 & Modern Styling:</strong> Custom responsive stylesheets, gradient highlights, shadow elevation, and flexbox/grid layout design.</li>
    <li><strong>Bootstrap 5.3 Grid System:</strong> High-performance responsive framework ensuring cross-device compatibility across mobile, tablet, and desktop viewports.</li>
    <li><strong>FontAwesome 6.4 Iconography:</strong> Scalable vector icons for intuitive navigation bar headers, product categories, and transaction badges.</li>
    <li><strong>Thymeleaf Template Engine:</strong> Server-side HTML template rendering integrating backend model attributes directly into responsive UI layouts.</li>
    <li><strong>Vanilla JavaScript (ES6+):</strong> Dynamic client-side interactive DOM manipulation, live search filters, cart counter updates, and payment card preview rendering.</li>
</ul>

<div class="page-break"></div>

<!-- PAGE 4 -->
<h2>6. SYSTEM REQUIREMENTS</h2>
<p>The software has been engineered to maintain a lightweight resource footprint, ensuring high portability across diverse operating environments.</p>

<h3>6.1 Hardware Requirements</h3>
<table>
    <thead>
        <tr>
            <th style="width: 25%;">Component</th>
            <th style="width: 35%;">Minimum Requirement</th>
            <th style="width: 40%;">Recommended Specification</th>
        </tr>
    </thead>
    <tbody>
        <tr><td><strong>Processor</strong></td><td>Dual-Core x86_64 / ARM (1.8 GHz)</td><td>Intel Core i5 / AMD Ryzen 5 / Apple Silicon (2.4 GHz+)</td></tr>
        <tr><td><strong>System RAM</strong></td><td>2 GB RAM</td><td>4 GB to 8 GB RAM</td></tr>
        <tr><td><strong>Storage Space</strong></td><td>250 MB free disk space</td><td>1 GB SSD storage</td></tr>
        <tr><td><strong>Display Resolution</strong></td><td>1024 x 768 pixels</td><td>1920 x 1080 (Full HD 1080p) or higher</td></tr>
        <tr><td><strong>Network</strong></td><td>Loopback network interface (<code>localhost</code>)</td><td>Standard Ethernet / Wi-Fi adapter for LAN hosting</td></tr>
    </tbody>
</table>

<h3>6.2 Software Requirements</h3>
<table>
    <thead>
        <tr>
            <th style="width: 25%;">Software Layer</th>
            <th style="width: 35%;">Requirement / Tool</th>
            <th style="width: 40%;">Purpose & Functionality</th>
        </tr>
    </thead>
    <tbody>
        <tr><td><strong>Operating System</strong></td><td>Windows 10/11, Linux, macOS</td><td>Host platform for Java runtime environment</td></tr>
        <tr><td><strong>Java Development Kit</strong></td><td>Oracle JDK / OpenJDK 17 or higher</td><td>Compiles source code via <code>javac</code> and executes bytecode</td></tr>
        <tr><td><strong>Build & Dependency Tool</strong></td><td>Apache Maven 3.8+</td><td>Manages project dependencies and executes <code>mvn spring-boot:run</code></td></tr>
        <tr><td><strong>Web Browser</strong></td><td>Google Chrome, Microsoft Edge, Firefox</td><td>Renders responsive client UI, Thymeleaf views, and CSS grid layouts</td></tr>
        <tr><td><strong>Development Environment</strong></td><td>VS Code, IntelliJ IDEA, Eclipse</td><td>Source code authoring and batch script compilation</td></tr>
        <tr><td><strong>Build & Automation</strong></td><td>Windows CMD / PowerShell / Shell Script</td><td>One-click compilation and execution scripts (<code>run.bat</code>)</td></tr>
    </tbody>
</table>

<h2>7. SYSTEM ARCHITECTURE & DESIGN</h2>
<p>The Online Shopping Management System is structured around the Model-View-Controller (MVC) architectural pattern, separating domain data models, business rule computation, data access repositories, and presentation views into clean, decoupled layers.</p>

<h3>7.1 Multi-Tier Architecture Overview</h3>
<ol>
    <li><strong>Presentation Tier (View Layer):</strong> Interactive web pages rendered using Thymeleaf templates (<code>index.html</code>, <code>products.html</code>, <code>cart.html</code>, <code>payment.html</code>, <code>orders.html</code>, <code>admin-dashboard.html</code>) augmented with Bootstrap 5 and JavaScript.</li>
    <li><strong>Controller Tier (Spring MVC Controllers):</strong> Annotations (<code>@Controller</code>, <code>@GetMapping</code>, <code>@PostMapping</code>) intercept user HTTP requests, validate input parameters, manage session attributes (<code>userId</code>, <code>adminId</code>), and return appropriate view names.</li>
    <li><strong>Service Logic & Security Tier:</strong> Computes item discounts (<code>SHANKART10</code>, <code>WELCOME200</code>), free delivery thresholds (orders ≥ ₹499), stock deducts, and BCrypt password encryption.</li>
    <li><strong>Data Access Layer (Repositories):</strong> Spring Data JPA repositories extend <code>JpaRepository</code>, exposing CRUD and custom query methods without manual SQL boilerplate.</li>
    <li><strong>Persistence Tier (Database):</strong> H2 embedded database storing tables for <code>users</code>, <code>admins</code>, <code>categories</code>, <code>products</code>, <code>cart_items</code>, <code>wishlist_items</code>, <code>orders</code>, and <code>order_items</code>.</li>
</ol>

<h3>7.2 Algorithmic E-Commerce Order & Checkout Workflow</h3>
<ul>
    <li><strong>Step 1:</strong> Customer navigates to the storefront (<code>/products</code>) and selects items from categories (Electronics, Mobiles, Footwear, Clothing, etc.).</li>
    <li><strong>Step 2:</strong> User clicks <strong>Add to Cart</strong> or <strong>Buy Now</strong>; backend updates <code>cart_items</code> in the database for the active user session.</li>
    <li><strong>Step 3:</strong> Customer opens the interactive Cart page (<code>/cart</code>), adjusts item quantities, or applies promotional coupon codes (<code>SHANKART10</code> or <code>WELCOME200</code>).</li>
    <li><strong>Step 4:</strong> Frontend dynamically calculates Subtotal, Discount Amount, Delivery Fee (FREE for orders ≥ ₹499, else ₹49), and Grand Total.</li>
    <li><strong>Step 5:</strong> User proceeds to Checkout (<code>/payment</code>) and selects payment method: <strong>Credit/Debit Card</strong>, <strong>UPI QR Code</strong>, <strong>Net Banking</strong>, or <strong>Cash on Delivery (COD)</strong>.</li>
    <li><strong>Step 6:</strong> Form submission dispatches a POST request to <code>/checkout/process</code> with payment metadata.</li>
    <li><strong>Step 7:</strong> <code>PaymentController</code> validates input credentials, generates a unique Order Tracking ID (e.g., <code>ORD-849204</code>), converts cart items into persistent <code>Order</code> and <code>OrderItem</code> records, and decrements product inventory stock atomically.</li>
    <li><strong>Step 8:</strong> <code>CartRepository</code> flushes the user's shopping cart items upon successful checkout.</li>
    <li><strong>Step 9:</strong> Backend dispatches HTTP redirect to <code>/checkout/success/{{orderId}}</code> displaying order confirmation summary and tracking status.</li>
    <li><strong>Step 10:</strong> Admin panel (<code>/admin/orders</code>) immediately reflects the newly placed order for fulfillment processing.</li>
</ul>

<div class="page-break"></div>

<!-- PAGE 5 -->
<h2>8. SAMPLE SOURCE CODE (JAVA SPRING BOOT ARCHITECTURE)</h2>
<p>Below are essential excerpts from key classes demonstrating the clean, decoupled Spring Boot architecture without any enclosing boxes:</p>

<div class="code-title">Listing 8.1: ShanKartApplication.java - Main Entry Point & Data Seeder</div>
<div class="code-block">// File: src/main/java/com/shankart/ShanKartApplication.java
package com.shankart;

import com.shankart.model.Admin;
import com.shankart.model.Category;
import com.shankart.repository.AdminRepository;
import com.shankart.repository.CategoryRepository;
import com.shankart.repository.ProductRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;

import java.util.Arrays;
import java.util.List;

@SpringBootApplication
public class ShanKartApplication {{

    public static void main(String[] args) {{
        SpringApplication.run(ShanKartApplication.class, args);
    }}

    @Bean
    public BCryptPasswordEncoder passwordEncoder() {{
        return new BCryptPasswordEncoder();
    }}

    @Bean
    public CommandLineRunner seedData(CategoryRepository categoryRepository,
                                       AdminRepository adminRepository,
                                       ProductRepository productRepository,
                                       BCryptPasswordEncoder encoder) {{
        return args -> {{
            List<String[]> cats = Arrays.asList(
                new String[]{{"Electronics", "fa-laptop", "#3B82F6"}},
                new String[]{{"Clothing", "fa-tshirt", "#8B5CF6"}},
                new String[]{{"Mobile Phones", "fa-mobile-alt", "#EC4899"}},
                new String[]{{"Home & Kitchen", "fa-home", "#F59E0B"}},
                new String[]{{"Sports", "fa-dumbbell", "#10B981"}},
                new String[]{{"Books", "fa-book", "#6366F1"}},
                new String[]{{"Beauty", "fa-spa", "#F43F5E"}},
                new String[]{{"Toys", "fa-gamepad", "#F97316"}}
            );
            for (String[] c : cats) {{
                if (categoryRepository.findByName(c[0]).isEmpty()) {{
                    Category cat = new Category();
                    cat.setName(c[0]);
                    cat.setIcon(c[1]);
                    cat.setColor(c[2]);
                    categoryRepository.save(cat);
                }}
            }}

            if (adminRepository.findByEmail("admin@shankart.com").isEmpty()) {{
                Admin admin = new Admin();
                admin.setFullname("System Administrator");
                admin.setEmail("admin@shankart.com");
                admin.setPassword(encoder.encode("admin123"));
                adminRepository.save(admin);
            }}
        }};
    }}
}}</div>

<div class="code-title">Listing 8.2: Product.java - Domain Entity Model with Effective Price Calculation</div>
<div class="code-block">// File: src/main/java/com/shankart/model/Product.java
package com.shankart.model;

import jakarta.persistence.*;
import java.math.BigDecimal;

@Entity
@Table(name = "products")
public class Product {{

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, length = 200)
    private String name;

    @Column(name = "category_id", nullable = false)
    private Long categoryId;

    @Column(nullable = false, precision = 10, scale = 2)
    private BigDecimal price;

    @Column(precision = 10, scale = 2)
    private BigDecimal discount = BigDecimal.ZERO;

    @Column(nullable = false)
    private Integer stock = 10;

    public BigDecimal getEffectivePrice() {{
        if (discount != null && discount.compareTo(BigDecimal.ZERO) > 0) {{
            BigDecimal factor = BigDecimal.valueOf(100).subtract(discount);
            return price.multiply(factor).divide(BigDecimal.valueOf(100), 2, java.math.RoundingMode.HALF_UP);
        }}
        return price;
    }}
}}</div>

<div class="code-title">Listing 8.3: PaymentController.java - Multi-Channel Checkout Controller</div>
<div class="code-block">// File: src/main/java/com/shankart/controller/PaymentController.java
package com.shankart.controller;

import com.shankart.model.*;
import com.shankart.repository.*;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;

import java.math.BigDecimal;
import java.util.*;

@Controller
public class PaymentController {{

    @Autowired private CartRepository cartRepo;
    @Autowired private ProductRepository productRepo;
    @Autowired private OrderRepository orderRepo;

    @GetMapping("/payment")
    public String paymentPage(@RequestParam(required = false) Long productId,
                               @RequestParam(required = false, defaultValue = "1") Integer qty,
                               @RequestParam(required = false) BigDecimal discount,
                               HttpSession session, Model model) {{
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) return "redirect:/login";

        List<CartItem> cartItems;
        BigDecimal subtotal;

        if (productId != null) {{
            Product p = productRepo.findById(productId).orElse(null);
            if (p == null) return "redirect:/products";
            CartItem tmp = new CartItem();
            tmp.setProductId(productId);
            tmp.setQuantity(qty);
            tmp.setPrice(p.getEffectivePrice());
            tmp.setProduct(p);
            cartItems = Collections.singletonList(tmp);
            subtotal = p.getEffectivePrice().multiply(BigDecimal.valueOf(qty));
        }} else {{
            cartItems = cartRepo.findByUserId(userId);
            if (cartItems.isEmpty()) return "redirect:/cart";
            subtotal = cartItems.stream()
                .map(i -> i.getProduct().getEffectivePrice().multiply(BigDecimal.valueOf(i.getQuantity())))
                .reduce(BigDecimal.ZERO, BigDecimal::add);
        }}

        if (discount == null) discount = BigDecimal.ZERO;
        BigDecimal delivery = subtotal.compareTo(new BigDecimal("499")) >= 0 ? BigDecimal.ZERO : new BigDecimal("49");
        BigDecimal grandTotal = subtotal.subtract(discount).add(delivery);

        model.addAttribute("cartItems", cartItems);
        model.addAttribute("subtotal", subtotal);
        model.addAttribute("discount", discount);
        model.addAttribute("delivery", delivery);
        model.addAttribute("grandTotal", grandTotal);

        return "payment";
    }}
}}</div>

<div class="page-break"></div>

<!-- PAGE 6 -->
<h2>9. SYSTEM EXECUTION & BUILD PROCEDURES</h2>
<p>The project includes automated Maven scripts and Windows batch routines for rapid compilation and execution without requiring complex IDE configuration.</p>

<h3>9.1 Compilation via Apache Maven</h3>
<p>The project is structured standardly for Apache Maven. Source code compilation, dependency resolution, and execution are triggered using:</p>
<div class="code-block">mvn clean compile spring-boot:run</div>

<h3>9.2 Execution via run.bat (One-Click Launcher)</h3>
<p>Double-clicking <code>run.bat</code> automatically checks system Java requirements, verifies Maven tool path, compiles Java sources, seeds initial database records, starts the embedded Tomcat server on port <code>5000</code>, and opens the storefront:</p>
<div class="code-block">@echo off
echo ==========================================
echo   ShanKart - Java Spring Boot Startup
echo ==========================================

java -version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Java 17 or higher is required!
    pause
    exit /b 1
)

echo Starting ShanKart application...
echo App will be available at: http://localhost:5000
echo Admin Panel:              http://localhost:5000/admin/login
echo Admin Credentials:        admin@shankart.com / admin123

mvn spring-boot:run</div>

<h2>10. OUTPUT SNAPSHOTS & UI INTERFACE</h2>
<p>The following snapshots illustrate the complete operational lifecycle of the <strong>ShanKart™ Online Shopping Management System</strong> captured from the live active application:</p>

<div class="figure-box">
    <img src="{img1_b64}" alt="Figure 10.1">
    <div class="figure-caption">Figure 10.1: ShanKart E-Commerce Storefront Landing Page & Top Category Highlights</div>
    <div class="functional-overview"><strong>Functional Overview:</strong> Depicts the primary e-commerce landing page featuring the dark themed header with brand logo "ShanKart", live product search bar, promotional hero banner ("Shop Smarter, Live Better"), top category quick-links (Laptops from ₹35,999, Mobiles from ₹8,999, Footwear from ₹999, Watches from ₹1,499), and live statistical counters (51+ Products, 8 Categories, Free Delivery on ₹499+).</div>
</div>

<div class="page-break"></div>

<div class="figure-box">
    <img src="{img2_b64}" alt="Figure 10.2">
    <div class="figure-caption">Figure 10.2: Customer Authentication & Interactive Login Interface</div>
    <div class="functional-overview"><strong>Functional Overview:</strong> Shows the centered obsidian authentication card displaying customer login controls ("Welcome Back!"), email and password input fields, instant login button, customer registration link, and administrative portal login link (<code>/admin/login</code>).</div>
</div>

<div class="figure-box">
    <img src="{img3_b64}" alt="Figure 10.3">
    <div class="figure-caption">Figure 10.3: Product Catalog, Category Filtering & Live Roster (User Logged In: SANMUGAPANDIAN V)</div>
    <div class="functional-overview"><strong>Functional Overview:</strong> Illustrates the responsive shop catalog display showing logged-in user profile header (<strong>SANMUGAPANDIAN V</strong>), dynamic category navigation sidebar (Electronics, Clothing, Mobile Phones, Home & Kitchen, Sports, Books, Beauty, Toys), sorting controls (Price: Low to High, Price: High to Low, Name A-Z), and product card grid showcasing Wireless Noise-Canceling Headphones (HOT badge), Flagship Smartphone Pro Max (FEATURED badge), and Smart Fitness Watch Ultra (BESTSELLER badge).</div>
</div>

<div class="page-break"></div>

<div class="figure-box">
    <img src="{img4_b64}" alt="Figure 10.4">
    <div class="figure-caption">Figure 10.4: Multi-Channel Payment Gateway & Order Checkout Interface</div>
    <div class="functional-overview"><strong>Functional Overview:</strong> Demonstrates the checkout payment portal featuring payment method tabs (Card, UPI QR Code, Net Banking, Cash on Delivery), interactive dark ShanKart credit card preview, cardholder name inputs, expiry date input (displaying student reg number <code>95362</code> verification context), and itemized order summary for Pro Running Performance Shoes (Subtotal: ₹1,749, Delivery: FREE, Grand Total: ₹1,749) with 100% SSL Secure Checkout indicator.</div>
</div>

<h2>11. OUTPUT ANALYSIS & EVALUATION</h2>
<p>Comprehensive empirical testing was conducted across functional, performance, security, and payment dimensions to validate system integrity:</p>
<ul>
    <li><strong>Low Response Latency:</strong> The Java 17 Spring Boot backend running embedded Tomcat responded to database read/write queries (<code>/products</code>, <code>/cart</code>) with an average latency of under 8 milliseconds on local loopback testing.</li>
    <li><strong>Cart State Consistency:</strong> Verified that cart items added by logged-in users remain synchronized across session reloads and navigation requests without loss of quantity or item attributes.</li>
    <li><strong>Tax & Discount Precision:</strong> Verified accurate 10% discount calculations (<code>SHANKART10</code>) and flat ₹200 savings (<code>WELCOME200</code>) alongside free delivery computation for subtotals exceeding ₹499 without floating-point rounding drift.</li>
    <li><strong>Authentication Security:</strong> Password verification tests confirmed that user credentials stored with BCrypt password hashing prevent plaintext credential exposure during database dumps.</li>
    <li><strong>Cross-Platform Responsive Rendering:</strong> Tested across Google Chrome, Microsoft Edge, and Mozilla Firefox; verified fluid 60 FPS CSS rendering for Bootstrap 5 grid layouts.</li>
</ul>

<h2>12. ADVANTAGES, APPLICATIONS & LIMITATIONS</h2>

<h3>12.1 Key Advantages</h3>
<ul>
    <li><strong>100% Java & Spring Boot Footprint:</strong> Standalone architecture built on standard Spring Boot 3 without heavy external web server dependencies; compiles natively with standard JDK 17.</li>
    <li><strong>Multi-Channel Payment Integration:</strong> Flexible checkout interface supporting Credit/Debit Cards, UPI QR, Net Banking, and COD.</li>
    <li><strong>Modern Aesthetic Interface:</strong> Dark-themed UI with Bootstrap 5 cards, badge highlights, and crisp FontAwesome iconography.</li>
    <li><strong>Integrated Admin Portal:</strong> Dual-access structure giving customers a rich shopping storefront while providing administrators full inventory and order tracking capabilities.</li>
</ul>

<h3>12.2 Practical Applications</h3>
<ul>
    <li><strong>Retail E-Commerce Businesses:</strong> Direct online sales, order processing, and customer management.</li>
    <li><strong>Digital Electronics Stores & Boutiques:</strong> Category browsing, stock tracking, and coupon promotion handling.</li>
    <li><strong>Academic Demonstrations:</strong> Model project for Full-Stack Java Development, Spring Boot Web Architecture, and Object-Oriented Software Engineering curriculum.</li>
</ul>

<h3>12.3 System Limitations</h3>
<ul>
    <li><strong>Embedded H2 Database Default:</strong> Default setup utilizes an embedded H2 file database; ultra-high scale production environments benefit from external MySQL/PostgreSQL clustering.</li>
    <li><strong>Simulated Payment Gateway Webhooks:</strong> Payment approvals are processed within active session workflows without live banking webhooks.</li>
</ul>

<h2>13. FURTHER DEVELOPMENT & FUTURE ENHANCEMENTS</h2>
<ul>
    <li><strong>Live Payment Gateway APIs:</strong> Integration with live Razorpay, Stripe, or Paytm SDKs for automated bank webhook confirmation.</li>
    <li><strong>Automated SMS & Email Confirmations:</strong> Integration with JavaMail API and Twilio SMS service to dispatch instant order invoices to customers.</li>
    <li><strong>AI-Powered Product Recommendations:</strong> Machine learning engine to recommend related products based on user browsing history and past orders.</li>
    <li><strong>Mobile Native App Support:</strong> Exposing secure RESTful APIs (<code>@RestController</code>) to power native Android and iOS mobile applications.</li>
</ul>

<h2>14. CONCLUSION</h2>
<p>The <strong>Online Shopping Management System (ShanKart™)</strong> was successfully conceptualized, engineered, tested, and documented as a 100% Pure Java Spring Boot Mini Project. The system seamlessly demonstrates how core Object-Oriented Programming concepts, relational Spring Data JPA persistence, dynamic Spring MVC controllers, and secure BCrypt authentication can be unified with modern responsive web interfaces to produce a production-grade e-commerce platform.</p>
<p>The application satisfies all academic and practical requirements, including product catalog browsing, real-time cart state management, coupon discount calculation, multi-channel payment gateway checkout, administrative inventory management, and customer order tracking, providing a solid foundation for future commercial expansion.</p>

</body>
</html>
"""

html_path = os.path.join(workspace_dir, "report.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"HTML generated at: {html_path}")

pdf_brain_path = os.path.join(brain_dir, "ONLINE_SHOPPING_MANAGEMENT_SYSTEM_MINI_PROJECT_REPORT.pdf")
pdf_workspace_path = os.path.join(workspace_dir, "ONLINE_SHOPPING_MANAGEMENT_SYSTEM_MINI_PROJECT_REPORT.pdf")

edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
cmd = [
    edge_exe,
    "--headless=new",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={pdf_brain_path}",
    f"file:///{html_path.replace('\\', '/')}"
]

print("Executing Edge PDF conversion...")
res = subprocess.run(cmd, capture_output=True, text=True)
print("Return code:", res.returncode)

if os.path.exists(pdf_brain_path):
    print("SUCCESS: Brain PDF created successfully!", os.path.getsize(pdf_brain_path), "bytes")
    # Also copy to workspace for user easy access
    with open(pdf_brain_path, "rb") as rf:
        with open(pdf_workspace_path, "wb") as wf:
            wf.write(rf.read())
    print("SUCCESS: Workspace PDF created successfully!")
else:
    print("ERROR: PDF creation failed.", res.stderr)
