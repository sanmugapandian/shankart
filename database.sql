-- ShanKart - Online Shopping Management System Database Schema & Initial Data
-- Database: online_shopping_db

CREATE DATABASE IF NOT EXISTS online_shopping_db DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE online_shopping_db;

-- 1. Users Table
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(20) NOT NULL,
    password VARCHAR(255) NOT NULL,
    address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. Admins Table
CREATE TABLE IF NOT EXISTS admins (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. Categories Table
CREATE TABLE IF NOT EXISTS categories (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    icon VARCHAR(50) DEFAULT 'fa-box'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. Products Table
CREATE TABLE IF NOT EXISTS products (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(200) NOT NULL,
    category_id INT NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    discount DECIMAL(10,2) DEFAULT 0.00,
    stock INT NOT NULL DEFAULT 10,
    brand VARCHAR(100) DEFAULT 'Generic',
    image VARCHAR(500) NOT NULL,
    rating DECIMAL(2,1) DEFAULT 4.5,
    badge VARCHAR(50) DEFAULT '',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. Cart Table
CREATE TABLE IF NOT EXISTS cart (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 6. Wishlist Table
CREATE TABLE IF NOT EXISTS wishlist (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    product_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE,
    UNIQUE KEY user_prod_unique (user_id, product_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 7. Orders Table
CREATE TABLE IF NOT EXISTS orders (
    id INT PRIMARY KEY AUTO_INCREMENT,
    order_number VARCHAR(50) NOT NULL UNIQUE,
    user_id INT NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    payment_method VARCHAR(50) NOT NULL,
    shipping_address TEXT NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'Pending',
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 8. Order Items Table
CREATE TABLE IF NOT EXISTS order_items (
    id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------
-- SEED DATA (ON DUPLICATE KEY UPDATE ensures 51 items populated without FK errors)
-- --------------------------------------------------------

-- Insert 8 Categories
INSERT INTO categories (id, name, description, icon) VALUES
(1, 'Electronics & Mobiles', 'Smartphones, audio, laptops, and smart gadgets', 'fa-mobile-screen-button'),
(2, 'Fashion & Clothing', 'Trendy clothing, footwear, and apparel', 'fa-shirt'),
(3, 'Home & Kitchen', 'Home decor, cookware, and living essentials', 'fa-house-user'),
(4, 'Books & Literature', 'Best-selling books, novels, and literature', 'fa-book'),
(5, 'Sports & Fitness', 'Gym equipment, activewear, and outdoor gear', 'fa-dumbbell'),
(6, 'Watches & Accessories', 'Bags, luxury watches, and travel accessories', 'fa-glasses'),
(7, 'Home Appliances', 'Kitchen appliances, air fryers, and vacuum cleaners', 'fa-blender'),
(8, 'Beauty & Personal Care', 'Skincare serums, grooming kits, and fragrances', 'fa-pump-soap')
ON DUPLICATE KEY UPDATE name=VALUES(name), description=VALUES(description), icon=VALUES(icon);

-- Insert Default ShanKart Admin (Password: admin123)
INSERT INTO admins (id, name, email, password) VALUES
(1, 'ShanKart Administrator', 'admin@shankart.com', 'pbkdf2:sha256:600000$Qy19J21V$5d1ef546c1a8a25c6f3d8a0c2e64627d781b4efb1e843c08e5e8e80556f8df78')
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- Insert 51 ShanKart Products with Example Pictures across all 8 Categories
INSERT INTO products (id, name, category_id, description, price, discount, stock, brand, image, rating, badge) VALUES

-- Category 1: Electronics & Mobiles
(1, 'Apple iPhone 15 (128 GB) - Black', 1, 'Dynamic Island, 48MP Main camera, USB-C, Durable color-infused glass and aluminum design.', 69999.00, 79900.00, 15, 'Apple', 'https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=600&auto=format&fit=crop&q=80', 4.9, 'BESTSELLER'),
(2, 'Samsung Galaxy S23 5G (Phantom Black)', 1, 'Snapdragon 8 Gen 2, 50MP Nightography camera, 120Hz Dynamic AMOLED display.', 54999.00, 74999.00, 20, 'Samsung', 'https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=600&auto=format&fit=crop&q=80', 4.7, 'TOP RATED'),
(3, 'Sony WH-1000XM5 Wireless Headphones', 1, 'Industry-leading noise canceling with 8 microphones, 30-hour battery life, crystal clear hands-free calling.', 24990.00, 29990.00, 12, 'Sony', 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&auto=format&fit=crop&q=80', 4.8, 'PREMIUM'),
(4, 'boAt Rockerz 450 Bluetooth Headphones', 1, '40mm dynamic drivers, up to 15 hours playback, adaptive earcups, and HD immersive audio.', 1299.00, 3990.00, 45, 'boAt', 'https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=600&auto=format&fit=crop&q=80', 4.4, 'HOT DEAL'),
(5, 'Noise ColorFit Pulse 2 Smartwatch', 1, '1.8-inch display, 550 nits brightness, 50+ sports modes, 24/7 heart rate & SpO2 tracking.', 1799.00, 4999.00, 30, 'Noise', 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&auto=format&fit=crop&q=80', 4.5, 'TRENDING'),
(6, 'Apple iPad Air M2 (11-inch, Wi-Fi)', 1, 'Stunning Liquid Retina display, Apple M2 chip, 12MP Ultra Wide front camera, Touch ID.', 59900.00, 64900.00, 8, 'Apple', 'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=600&auto=format&fit=crop&q=80', 4.9, 'NEW RELEASE'),
(7, 'HP Pavilion 15 Core i5 13th Gen Laptop', 1, '16GB DDR4 RAM, 512GB SSD, 15.6-inch FHD Display, Iris Xe Graphics, Windows 11 + MS Office.', 56490.00, 68900.00, 10, 'HP', 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600&auto=format&fit=crop&q=80', 4.6, 'POPULAR'),
(8, 'JBL Flip 6 Portable Bluetooth Speaker', 1, '2-way speaker system, IP67 waterproof & dustproof, 12 hours playtime, PartyBoost audio.', 9999.00, 13999.00, 25, 'JBL', 'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=600&auto=format&fit=crop&q=80', 4.7, 'BESTSELLER'),
(9, 'Logitech MX Master 3S Wireless Performance Mouse', 1, '8K DPI any-surface tracking, quiet clicks, MagSpeed electromagnetic scrolling wheel.', 8995.00, 10995.00, 12, 'Logitech', 'https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=600&auto=format&fit=crop&q=80', 4.9, 'TOP RATED'),
(10, 'Keychron K2 V2 Wireless Mechanical Keyboard', 1, 'RGB backlit compact 75% layout, Gateron G Pro Brown switches, Bluetooth 5.1.', 7499.00, 8999.00, 15, 'Keychron', 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600&auto=format&fit=crop&q=80', 4.8, 'POPULAR'),
(11, 'Realme 10000mAh 12W Power Bank', 1, 'Dual output ports, 14-layer circuit protection, 3D curved texture grip.', 999.00, 1499.00, 35, 'Realme', 'https://images.unsplash.com/photo-1609592424109-dd9892f1b177?w=600&auto=format&fit=crop&q=80', 4.6, 'HOT DEAL'),

-- Category 2: Fashion & Clothing
(12, 'Nike Air Max Running Shoes for Men', 2, 'Cushioned foam midsole, breathable mesh upper, rubber outsole for traction and durability.', 4495.00, 6995.00, 18, 'Nike', 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&auto=format&fit=crop&q=80', 4.8, 'HOT DEAL'),
(13, 'Adidas Performance Men Track Pants', 2, 'AEROREADY moisture-absorbing technology, side zip pockets, elastic waist with drawcord.', 1899.00, 2999.00, 30, 'Adidas', 'https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=600&auto=format&fit=crop&q=80', 4.5, 'TOP RATED'),
(14, 'Levi\'s 511 Slim Fit Men\'s Denim Jeans', 2, 'Classic 5-pocket denim styling, stretch cotton blend, durable stitching, machine washable.', 2199.00, 3599.00, 25, 'Levi\'s', 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=600&auto=format&fit=crop&q=80', 4.6, 'BESTSELLER'),
(15, 'Puma Men\'s Fleece Hooded Sweatshirt', 2, 'Soft cotton fleece blend, kangaroo pocket, ribbed cuffs, iconic Puma cat logo print.', 1699.00, 2999.00, 22, 'Puma', 'https://images.unsplash.com/photo-1556905055-8f358a7a47b2?w=600&auto=format&fit=crop&q=80', 4.4, 'TRENDING'),
(16, 'Allen Solly Men\'s Formal Cotton Shirt', 2, '100% premium woven cotton, full sleeve, button-down collar, perfect for business meetings.', 1299.00, 1999.00, 35, 'Allen Solly', 'https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=600&auto=format&fit=crop&q=80', 4.5, 'POPULAR'),
(17, 'US Polo Assn Men\'s Solid Cotton T-Shirt', 2, 'Breathable soft cotton pique fabric, classic polo collar, embroidered brand emblem.', 899.00, 1499.00, 40, 'US Polo', 'https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600&auto=format&fit=crop&q=80', 4.6, 'BESTSELLER'),
(18, 'Woodland Men\'s Genuine Leather Casual Shoes', 2, 'Heavy duty nubuck leather, sturdy rubber lug sole for grip, cushioned collar.', 3495.00, 4995.00, 15, 'Woodland', 'https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=600&auto=format&fit=crop&q=80', 4.7, 'PREMIUM'),

-- Category 3: Home & Kitchen
(19, 'Prestige Iris 750W Mixer Grinder', 3, '3 stainless steel jars + 1 juicer jar, 750 watt heavy duty motor, sturdy handles.', 2899.00, 4295.00, 20, 'Prestige', 'https://images.unsplash.com/photo-1570222094114-d054a817e56b?w=600&auto=format&fit=crop&q=80', 4.6, 'BESTSELLER'),
(20, 'Milton Thermosteel 1000ml Water Bottle', 3, 'Vacuum insulated double wall stainless steel flask, keeps drinks hot or cold for 24 hours.', 899.00, 1299.00, 40, 'Milton', 'https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=600&auto=format&fit=crop&q=80', 4.7, 'POPULAR'),
(21, 'Solimo Cotton King Size Bedsheet with Covers', 3, '210 TC 100% cotton double bedsheet in modern geometric print, soft & breathable.', 1199.00, 1899.00, 28, 'Solimo', 'https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=600&auto=format&fit=crop&q=80', 4.4, 'TRENDING'),
(22, 'Pigeon 3-Litre Aluminum Pressure Cooker', 3, 'Strong virgin aluminum body, food grade rubber gasket, precision weight valve.', 949.00, 1495.00, 30, 'Pigeon', 'https://images.unsplash.com/photo-1584992236310-6edddc08acff?w=600&auto=format&fit=crop&q=80', 4.5, 'HOT DEAL'),
(23, 'Hawkins Non-Stick Deep Fry Pan 2 Litre', 3, 'High quality non-stick coating, heavy 3.25mm thickness, stay-cool plastic handle.', 799.00, 1150.00, 25, 'Hawkins', 'https://images.unsplash.com/photo-1593618998160-e34014e67546?w=600&auto=format&fit=crop&q=80', 4.6, 'TOP RATED'),
(24, 'Borosil Glass Airtight Storage Containers (Set of 3)', 3, '100% borosilicate glass, microwave & oven safe, leak-proof clip lock lids.', 699.00, 999.00, 35, 'Borosil', 'https://images.unsplash.com/photo-1584269600464-37b1b58a9fe7?w=600&auto=format&fit=crop&q=80', 4.7, 'POPULAR'),

-- Category 4: Books & Literature
(25, 'Atomic Habits by James Clear (Hardcover)', 4, 'An Easy & Proven Way to Build Good Habits & Break Bad Ones. Over 15 Million Copies Sold.', 499.00, 799.00, 50, 'Penguin', 'https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=600&auto=format&fit=crop&q=80', 4.9, 'BESTSELLER'),
(26, 'The Psychology of Money by Morgan Housel', 4, 'Timeless lessons on wealth, greed, and happiness. Essential reading for financial freedom.', 350.00, 499.00, 60, 'Jaico', 'https://images.unsplash.com/photo-1589829085413-56de8ae18c73?w=600&auto=format&fit=crop&q=80', 4.8, 'TOP RATED'),
(27, 'Rich Dad Poor Dad by Robert T. Kiyosaki', 4, 'What the rich teach their kids about money that the poor and middle class do not!', 399.00, 599.00, 45, 'Plata', 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=600&auto=format&fit=crop&q=80', 4.8, 'BESTSELLER'),
(28, 'Ikigai: The Japanese Secret to a Long & Happy Life', 4, 'Discovering your purpose in life, Japanese wisdom for health and longevity.', 320.00, 499.00, 40, 'Penguin', 'https://images.unsplash.com/photo-1532012197267-da84d127e765?w=600&auto=format&fit=crop&q=80', 4.7, 'POPULAR'),
(29, 'Parker Vector Stainless Steel Rollerball Pen', 4, 'Stainless steel barrel with gold plated clip, smooth blue ink refills, luxury gift box.', 549.00, 750.00, 30, 'Parker', 'https://images.unsplash.com/photo-1583485088034-697b5bc54ccd?w=600&auto=format&fit=crop&q=80', 4.6, 'PREMIUM'),

-- Category 5: Sports & Fitness
(30, 'Yonex Nanoray 18i Graphite Badminton Racket', 5, 'Ultra lightweight 77g graphite frame, isometric head shape, high tension support.', 2190.00, 3290.00, 15, 'Yonex', 'https://images.unsplash.com/photo-1626224583764-f87db24ac4ea?w=600&auto=format&fit=crop&q=80', 4.7, 'POPULAR'),
(31, 'Cosco Premier Football Size 5', 5, 'Synthetic hand-stitched leather cover, high latex bladder for optimal bounce and flight.', 649.00, 999.00, 25, 'Cosco', 'https://images.unsplash.com/photo-1614632537197-38a17061c2bd?w=600&auto=format&fit=crop&q=80', 4.5, 'BESTSELLER'),
(32, 'Boldfit TPE Yoga Mat 6mm with Carrying Strap', 5, 'Non-slip Eco-friendly TPE material, extra thick cushioning for workout, gym, and yoga.', 899.00, 1499.00, 35, 'Boldfit', 'https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=600&auto=format&fit=crop&q=80', 4.6, 'TRENDING'),
(33, 'Decathlon Nivia English Willow Cricket Bat', 5, 'Full size poplar willow bat, rubber grip handle, suitable for leather & tennis ball.', 1499.00, 2299.00, 12, 'Nivia', 'https://images.unsplash.com/photo-1531415074968-036ba1b575da?w=600&auto=format&fit=crop&q=80', 4.8, 'TOP RATED'),
(34, 'MuscleBlaze Raw Whey Protein 1kg', 5, '24g protein per serving, 5.4g BCAA, zero added sugar, labdoor certified purity.', 2499.00, 3299.00, 20, 'MuscleBlaze', 'https://images.unsplash.com/photo-1579722821273-0f6c7d44362f?w=600&auto=format&fit=crop&q=80', 4.7, 'BESTSELLER'),
(35, 'Nivia Heavy Duty Resistance Loop Bands Set', 5, 'Set of 5 natural latex resistance exercise bands for home workout and stretch.', 499.00, 899.00, 40, 'Nivia', 'https://images.unsplash.com/photo-1598289431512-b97b0917affc?w=600&auto=format&fit=crop&q=80', 4.5, 'HOT DEAL'),

-- Category 6: Watches & Accessories
(36, 'Titan Neo Analog Dial Men\'s Watch', 6, 'Stainless steel strap, quartz movement, 50m water resistance, mineral glass display.', 3495.00, 4995.00, 14, 'Titan', 'https://images.unsplash.com/photo-1524805444758-089113d48a6d?w=600&auto=format&fit=crop&q=80', 4.8, 'BESTSELLER'),
(37, 'Ray-Ban Polarized Aviator Sunglasses', 6, 'Gold metal frame, polarized green Classic G-15 lenses, 100% UV400 protection.', 6590.00, 8990.00, 10, 'Ray-Ban', 'https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=600&auto=format&fit=crop&q=80', 4.9, 'PREMIUM'),
(38, 'WildHorn Genuine Leather Men\'s Wallet', 6, 'Handcrafted bi-fold leather wallet with RFID blocking, multiple card slots, coin pocket.', 699.00, 1499.00, 40, 'WildHorn', 'https://images.unsplash.com/photo-1627123424574-724758594e93?w=600&auto=format&fit=crop&q=80', 4.6, 'HOT DEAL'),
(39, 'Fastrack Limitless FS1 Smart Watch', 6, '1.95-inch Horizon display, BT calling, 100+ sports modes, AI voice assistant.', 1495.00, 3995.00, 40, 'Fastrack', 'https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=600&auto=format&fit=crop&q=80', 4.4, 'POPULAR'),
(40, 'Xiaomi Mi Step Out 12L Backpack', 6, 'Multi-pocket compact daypack, water resistant polyester fabric, sturdy YKK zippers.', 499.00, 999.00, 60, 'Xiaomi', 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600&auto=format&fit=crop&q=80', 4.5, 'BESTSELLER'),
(41, 'Casio Vintage Digital Stainless Steel Watch', 6, 'Micro-light illumination, 1/100-second digital stopwatch, daily alarm, water resistant.', 1695.00, 2495.00, 20, 'Casio', 'https://images.unsplash.com/photo-1539185441755-769473a23570?w=600&auto=format&fit=crop&q=80', 4.8, 'TRENDING'),

-- Category 7: Home Appliances
(42, 'Philips Digital Air Fryer HD9252/90', 7, 'Rapid Air Technology, 90% less fat, 7 preset touch screen menus, 4.1L capacity.', 6995.00, 9995.00, 15, 'Philips', 'https://images.unsplash.com/photo-1585515320310-259814833e62?w=600&auto=format&fit=crop&q=80', 4.8, 'BESTSELLER'),
(43, 'Dyson V8 Cordless Vacuum Cleaner', 7, 'Powerful suction, up to 40 minutes fade-free power, anti-tangle motorbar cleaner head.', 32900.00, 39900.00, 6, 'Dyson', 'https://images.unsplash.com/photo-1558317374-067fb5f30001?w=600&auto=format&fit=crop&q=80', 4.9, 'PREMIUM'),
(44, 'Kent Grand+ 9-Litre RO Water Purifier', 7, 'RO + UV + UF + TDS Control mineralizer, zero water wastage technology.', 14500.00, 20000.00, 10, 'Kent', 'https://images.unsplash.com/photo-1542013936693-884638332954?w=600&auto=format&fit=crop&q=80', 4.7, 'TOP RATED'),
(45, 'Bajaj DX7 1000W Heavy Weight Dry Iron', 7, 'Golden American Heritage non-stick coated soleplate, thermal fuse safety.', 799.00, 1199.00, 30, 'Bajaj', 'https://images.unsplash.com/photo-1626806787461-102c1bfaaea1?w=600&auto=format&fit=crop&q=80', 4.5, 'HOT DEAL'),
(46, 'Havells Instanio 3-Litre Instant Water Heater', 7, 'Ultra thick stainless steel inner tank, color changing LED indicator knob.', 3299.00, 4990.00, 18, 'Havells', 'https://images.unsplash.com/photo-1584992236310-6edddc08acff?w=600&auto=format&fit=crop&q=80', 4.6, 'POPULAR'),

-- Category 8: Beauty & Personal Care
(47, 'Minimalist 10% Vitamin C Face Serum', 8, 'Brightening face serum with Centella water for glowing skin and dark spot reduction.', 699.00, 799.00, 45, 'Minimalist', 'https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=600&auto=format&fit=crop&q=80', 4.8, 'BESTSELLER'),
(48, 'Nivea Men Dark Spot Reduction Face Wash', 8, '10x whitening effect, deeply cleanses pores, removes excess oil and dullness.', 249.00, 350.00, 50, 'Nivea', 'https://images.unsplash.com/photo-1556228720-195a672e8a03?w=600&auto=format&fit=crop&q=80', 4.5, 'POPULAR'),
(49, 'Philips All-in-One Trimmer Series 3000', 8, '9-in-1 grooming kit for beard, hair, and body, self-sharpening stainless steel blades.', 1499.00, 1995.00, 30, 'Philips', 'https://images.unsplash.com/photo-1621607512214-68297480165e?w=600&auto=format&fit=crop&q=80', 4.7, 'TOP RATED'),
(50, 'L\'Oreal Paris Total Repair 5 Shampoo 650ml', 8, 'Fights 5 signs of damaged hair: hair fall, dryness, roughness, dullness, split ends.', 449.00, 699.00, 40, 'L\'Oreal', 'https://images.unsplash.com/photo-1535585209827-a15fcdbc4c2d?w=600&auto=format&fit=crop&q=80', 4.6, 'HOT DEAL'),
(51, 'Bombay Shaving Company Premium Grooming Kit', 8, 'Precision safety razor, shaving cream, post shave balm, shaving brush, microfiber towel.', 999.00, 1699.00, 25, 'Bombay Shaving', 'https://images.unsplash.com/photo-1616394584738-fc6e612e71b9?w=600&auto=format&fit=crop&q=80', 4.8, 'PREMIUM')
ON DUPLICATE KEY UPDATE 
name=VALUES(name), 
category_id=VALUES(category_id), 
description=VALUES(description), 
price=VALUES(price), 
discount=VALUES(discount), 
stock=VALUES(stock), 
brand=VALUES(brand), 
image=VALUES(image), 
rating=VALUES(rating), 
badge=VALUES(badge);
