package com.shankart.controller;

import com.shankart.model.*;
import com.shankart.repository.*;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import java.math.BigDecimal;
import java.util.*;

@Controller
@RequestMapping("/admin")
public class AdminController {

    @Autowired private AdminRepository adminRepo;
    @Autowired private UserRepository userRepo;
    @Autowired private ProductRepository productRepo;
    @Autowired private CategoryRepository categoryRepo;
    @Autowired private OrderRepository orderRepo;
    @Autowired private BCryptPasswordEncoder encoder;

    private boolean isAdmin(HttpSession session) {
        return session.getAttribute("adminId") != null;
    }

    // ── Login ─────────────────────────────────────────────────────────────────
    @GetMapping("/login")
    public String loginForm() { return "admin-login"; }

    @PostMapping("/login")
    public String login(@RequestParam String email,
                        @RequestParam String password,
                        HttpSession session,
                        RedirectAttributes ra) {
        Optional<Admin> opt = adminRepo.findByEmail(email);
        if (opt.isEmpty() || !encoder.matches(password, opt.get().getPassword())) {
            ra.addFlashAttribute("error", "Invalid admin credentials.");
            return "redirect:/admin/login";
        }
        session.setAttribute("adminId", opt.get().getId());
        session.setAttribute("adminName", opt.get().getName());
        return "redirect:/admin/dashboard";
    }

    @GetMapping("/logout")
    public String logout(HttpSession session) {
        session.removeAttribute("adminId");
        session.removeAttribute("adminName");
        return "redirect:/admin/login";
    }

    // ── Dashboard ─────────────────────────────────────────────────────────────
    @GetMapping("/dashboard")
    public String dashboard(HttpSession session, Model model) {
        if (!isAdmin(session)) return "redirect:/admin/login";
        model.addAttribute("totalProducts", productRepo.count());
        model.addAttribute("totalUsers", userRepo.count());
        model.addAttribute("totalOrders", orderRepo.count());
        BigDecimal revenue = orderRepo.findAll().stream()
            .filter(o -> !"Cancelled".equals(o.getStatus()))
            .map(Order::getTotalAmount)
            .reduce(BigDecimal.ZERO, BigDecimal::add);
        model.addAttribute("revenue", revenue);
        model.addAttribute("recentOrders", orderRepo.findAllByOrderByOrderDateDesc().stream().limit(5).toList());
        model.addAttribute("adminName", session.getAttribute("adminName"));
        return "admin-dashboard";
    }

    // ── Products ──────────────────────────────────────────────────────────────
    @GetMapping("/products")
    public String products(HttpSession session, Model model) {
        if (!isAdmin(session)) return "redirect:/admin/login";
        model.addAttribute("products", productRepo.findAll());
        model.addAttribute("categories", categoryRepo.findAll());
        model.addAttribute("adminName", session.getAttribute("adminName"));
        return "admin-products";
    }

    @PostMapping("/products/add")
    public String addProduct(@RequestParam String name,
                              @RequestParam Long categoryId,
                              @RequestParam BigDecimal price,
                              @RequestParam(required = false) BigDecimal discount,
                              @RequestParam(required = false) Integer stock,
                              @RequestParam(required = false) String description,
                              @RequestParam(required = false) String imageUrl,
                              @RequestParam(required = false) String badge,
                              HttpSession session,
                              RedirectAttributes ra) {
        if (!isAdmin(session)) return "redirect:/admin/login";
        Product p = new Product();
        p.setName(name);
        p.setCategoryId(categoryId);
        p.setPrice(price);
        p.setDiscount(discount != null ? discount : BigDecimal.ZERO);
        p.setStock(stock != null ? stock : 0);
        p.setDescription(description);
        p.setImageUrl(imageUrl);
        p.setBadge(badge);
        productRepo.save(p);
        ra.addFlashAttribute("success", "Product added successfully!");
        return "redirect:/admin/products";
    }

    @PostMapping("/products/edit/{id}")
    public String editProduct(@PathVariable Long id,
                               @RequestParam String name,
                               @RequestParam Long categoryId,
                               @RequestParam BigDecimal price,
                               @RequestParam(required = false) BigDecimal discount,
                               @RequestParam(required = false) Integer stock,
                               @RequestParam(required = false) String description,
                               @RequestParam(required = false) String imageUrl,
                               @RequestParam(required = false) String badge,
                               HttpSession session,
                               RedirectAttributes ra) {
        if (!isAdmin(session)) return "redirect:/admin/login";
        Product p = productRepo.findById(id).orElseThrow();
        p.setName(name);
        p.setCategoryId(categoryId);
        p.setPrice(price);
        p.setDiscount(discount != null ? discount : BigDecimal.ZERO);
        p.setStock(stock != null ? stock : 0);
        p.setDescription(description);
        p.setImageUrl(imageUrl);
        p.setBadge(badge);
        productRepo.save(p);
        ra.addFlashAttribute("success", "Product updated!");
        return "redirect:/admin/products";
    }

    @PostMapping("/products/delete/{id}")
    public String deleteProduct(@PathVariable Long id, HttpSession session, RedirectAttributes ra) {
        if (!isAdmin(session)) return "redirect:/admin/login";
        productRepo.deleteById(id);
        ra.addFlashAttribute("success", "Product deleted!");
        return "redirect:/admin/products";
    }

    // ── Orders ────────────────────────────────────────────────────────────────
    @GetMapping("/orders")
    public String orders(HttpSession session, Model model) {
        if (!isAdmin(session)) return "redirect:/admin/login";
        model.addAttribute("orders", orderRepo.findAllByOrderByOrderDateDesc());
        model.addAttribute("adminName", session.getAttribute("adminName"));
        return "admin-orders";
    }

    @PostMapping("/orders/status/{id}")
    public String updateStatus(@PathVariable Long id,
                                @RequestParam String status,
                                HttpSession session,
                                RedirectAttributes ra) {
        if (!isAdmin(session)) return "redirect:/admin/login";
        Order o = orderRepo.findById(id).orElseThrow();
        o.setStatus(status);
        orderRepo.save(o);
        ra.addFlashAttribute("success", "Order status updated to " + status);
        return "redirect:/admin/orders";
    }

    // ── Users ─────────────────────────────────────────────────────────────────
    @GetMapping("/users")
    public String users(HttpSession session, Model model) {
        if (!isAdmin(session)) return "redirect:/admin/login";
        model.addAttribute("users", userRepo.findAll());
        model.addAttribute("adminName", session.getAttribute("adminName"));
        return "admin-users";
    }
}
