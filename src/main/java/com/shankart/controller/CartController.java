package com.shankart.controller;

import com.shankart.model.*;
import com.shankart.repository.*;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import java.math.BigDecimal;
import java.util.*;

@Controller
public class CartController {

    @Autowired private CartRepository cartRepo;
    @Autowired private ProductRepository productRepo;
    @Autowired private WishlistRepository wishlistRepo;

    @GetMapping("/cart")
    public String cart(HttpSession session, Model model) {
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) return "redirect:/login";

        List<CartItem> items = cartRepo.findByUserId(userId);
        BigDecimal subtotal = items.stream()
            .map(i -> i.getProduct().getEffectivePrice().multiply(BigDecimal.valueOf(i.getQuantity())))
            .reduce(BigDecimal.ZERO, BigDecimal::add);

        model.addAttribute("cartItems", items);
        model.addAttribute("subtotal", subtotal);
        model.addAttribute("userName", session.getAttribute("userName"));
        model.addAttribute("userId", userId);
        model.addAttribute("cartCount", items.size());
        model.addAttribute("wishlistCount", wishlistRepo.countByUserId(userId));
        return "cart";
    }

    @PostMapping("/cart/add")
    public ResponseEntity<Map<String, Object>> addToCart(@RequestParam Long productId,
                                                          @RequestParam(defaultValue = "1") int quantity,
                                                          HttpSession session) {
        Map<String, Object> resp = new HashMap<>();
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) {
            resp.put("success", false); resp.put("message", "Please login"); return ResponseEntity.ok(resp);
        }
        Optional<CartItem> existing = cartRepo.findByUserIdAndProductId(userId, productId);
        if (existing.isPresent()) {
            CartItem ci = existing.get();
            ci.setQuantity(ci.getQuantity() + quantity);
            cartRepo.save(ci);
        } else {
            Product p = productRepo.findById(productId).orElseThrow();
            CartItem ci = new CartItem();
            ci.setUserId(userId);
            ci.setProductId(productId);
            ci.setQuantity(quantity);
            ci.setPrice(p.getEffectivePrice());
            cartRepo.save(ci);
        }
        int count = cartRepo.findByUserId(userId).size();
        resp.put("success", true);
        resp.put("message", "Added to cart!");
        resp.put("cartCount", count);
        return ResponseEntity.ok(resp);
    }

    @PostMapping("/cart/update")
    public ResponseEntity<Map<String, Object>> updateCart(@RequestParam Long cartId,
                                                           @RequestParam int quantity,
                                                           HttpSession session) {
        Map<String, Object> resp = new HashMap<>();
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) { resp.put("success", false); return ResponseEntity.ok(resp); }
        CartItem ci = cartRepo.findById(cartId).orElse(null);
        if (ci == null || !ci.getUserId().equals(userId)) { resp.put("success", false); return ResponseEntity.ok(resp); }
        if (quantity <= 0) {
            cartRepo.delete(ci);
        } else {
            ci.setQuantity(quantity);
            cartRepo.save(ci);
        }
        List<CartItem> items = cartRepo.findByUserId(userId);
        BigDecimal subtotal = items.stream()
            .map(i -> i.getProduct().getEffectivePrice().multiply(BigDecimal.valueOf(i.getQuantity())))
            .reduce(BigDecimal.ZERO, BigDecimal::add);
        resp.put("success", true);
        resp.put("cartCount", items.size());
        resp.put("subtotal", subtotal);
        return ResponseEntity.ok(resp);
    }

    @PostMapping("/cart/remove")
    public ResponseEntity<Map<String, Object>> removeFromCart(@RequestParam Long cartId,
                                                               HttpSession session) {
        Map<String, Object> resp = new HashMap<>();
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) { resp.put("success", false); return ResponseEntity.ok(resp); }
        CartItem ci = cartRepo.findById(cartId).orElse(null);
        if (ci != null && ci.getUserId().equals(userId)) cartRepo.delete(ci);
        int count = cartRepo.findByUserId(userId).size();
        resp.put("success", true);
        resp.put("cartCount", count);
        return ResponseEntity.ok(resp);
    }

    @GetMapping("/apply-coupon")
    public ResponseEntity<Map<String, Object>> applyCoupon(@RequestParam String code,
                                                            @RequestParam BigDecimal subtotal) {
        Map<String, Object> resp = new HashMap<>();
        BigDecimal discount = BigDecimal.ZERO;
        String msg = "";
        if ("SHANKART10".equalsIgnoreCase(code)) {
            discount = subtotal.multiply(BigDecimal.valueOf(0.10));
            msg = "10% discount applied!";
        } else if ("WELCOME200".equalsIgnoreCase(code)) {
            discount = new BigDecimal("200");
            if (discount.compareTo(subtotal) > 0) discount = subtotal;
            msg = "₹200 discount applied!";
        } else {
            resp.put("success", false); resp.put("message", "Invalid coupon code.");
            return ResponseEntity.ok(resp);
        }
        resp.put("success", true);
        resp.put("message", msg);
        resp.put("discount", discount);
        resp.put("total", subtotal.subtract(discount));
        return ResponseEntity.ok(resp);
    }
}
