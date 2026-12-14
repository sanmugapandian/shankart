package com.shankart;

import com.shankart.model.Admin;
import com.shankart.model.Category;
import com.shankart.model.Product;
import com.shankart.repository.AdminRepository;
import com.shankart.repository.CategoryRepository;
import com.shankart.repository.ProductRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;

import java.math.BigDecimal;
import java.util.Arrays;
import java.util.List;

@SpringBootApplication
public class ShanKartApplication {

    public static void main(String[] args) {
        SpringApplication.run(ShanKartApplication.class, args);
    }

    @Bean
    public BCryptPasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder();
    }

    @Bean
    public CommandLineRunner seedData(CategoryRepository categoryRepository,
                                       AdminRepository adminRepository,
                                       ProductRepository productRepository,
                                       BCryptPasswordEncoder encoder) {
        return args -> {
            // Seed categories if not present
            List<String[]> cats = Arrays.asList(
                new String[]{"Electronics", "fa-laptop", "#3B82F6"},
                new String[]{"Clothing", "fa-tshirt", "#8B5CF6"},
                new String[]{"Mobile Phones", "fa-mobile-alt", "#EC4899"},
                new String[]{"Home & Kitchen", "fa-home", "#F59E0B"},
                new String[]{"Sports", "fa-dumbbell", "#10B981"},
                new String[]{"Books", "fa-book", "#6366F1"},
                new String[]{"Beauty", "fa-spa", "#F43F5E"},
                new String[]{"Toys", "fa-gamepad", "#F97316"}
            );
            for (String[] c : cats) {
                if (categoryRepository.findByName(c[0]).isEmpty()) {
                    Category cat = new Category();
                    cat.setName(c[0]);
                    cat.setIcon(c[1]);
                    cat.setColor(c[2]);
                    categoryRepository.save(cat);
                }
            }

            // Seed admin if not present
            if (adminRepository.findByEmail("admin@shankart.com").isEmpty()) {
                Admin admin = new Admin();
                admin.setName("Admin");
                admin.setEmail("admin@shankart.com");
                admin.setPassword(encoder.encode("admin123"));
                adminRepository.save(admin);
                System.out.println("✅ Admin seeded: admin@shankart.com / admin123");
            }

            // Seed sample products if empty
            if (productRepository.count() == 0) {
                Category elec = categoryRepository.findByName("Electronics").orElse(null);
                Category mob = categoryRepository.findByName("Mobile Phones").orElse(null);
                Category cloth = categoryRepository.findByName("Clothing").orElse(null);
                Category sports = categoryRepository.findByName("Sports").orElse(null);
                Category home = categoryRepository.findByName("Home & Kitchen").orElse(null);

                List<Product> sampleProducts = List.of(
                    new Product(null, "Wireless Noise-Canceling Headphones", elec != null ? elec.getId() : 1L, "Premium wireless over-ear headphones with active noise cancellation and 30-hour battery life.", new BigDecimal("2999.00"), new BigDecimal("15"), 25, "AudioPro", "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500", new BigDecimal("4.8"), "HOT"),
                    new Product(null, "Flagship Smartphone Pro Max", mob != null ? mob.getId() : 3L, "6.7-inch OLED display, 108MP triple camera, 5000mAh battery, 5G enabled.", new BigDecimal("49999.00"), new BigDecimal("10"), 15, "TechBrand", "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500", new java.math.BigDecimal("4.9"), "FEATURED"),
                    new Product(null, "Smart Fitness Watch Ultra", elec != null ? elec.getId() : 1L, "Heart rate monitor, GPS tracking, water resistant up to 50m, 7-day battery life.", new BigDecimal("3499.00"), new BigDecimal("20"), 30, "FitLife", "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500", new BigDecimal("4.7"), "BESTSELLER"),
                    new Product(null, "Slim Fit Denim Jacket", cloth != null ? cloth.getId() : 2L, "Classic blue denim jacket made with 100% premium cotton for ultimate style and comfort.", new BigDecimal("1899.00"), new BigDecimal("25"), 20, "UrbanStyle", "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=500", new BigDecimal("4.6"), "NEW"),
                    new Product(null, "Pro Running Performance Shoes", sports != null ? sports.getId() : 5L, "Lightweight breathable mesh running shoes with cushioned responsive soles.", new BigDecimal("2499.00"), new BigDecimal("30"), 40, "SpeedRunner", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500", new BigDecimal("4.8"), "TRENDING"),
                    new Product(null, "Automatic Espresso Coffee Maker", home != null ? home.getId() : 4L, "15-bar pressure Italian pump coffee machine with milk frother wand.", new BigDecimal("8999.00"), new BigDecimal("12"), 10, "HomeBrew", "https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?w=500", new BigDecimal("4.7"), "FEATURED")
                );
                productRepository.saveAll(sampleProducts);
                System.out.println("✅ Sample products seeded.");
            }

            System.out.println("✅ ShanKart started on http://localhost:5000");
        };
    }
}
