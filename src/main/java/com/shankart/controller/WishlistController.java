package com.shankart.controller;

import com.shankart.model.*;
import com.shankart.repository.*;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;

import java.util.*;

@Controller
public class WishlistController {

    @Autowired private WishlistRepository wishlistRepo;
    @Autowired private ProductRepository productRepo;
    @Autowired private CartRepository cartRepo;

    @GetMapping("/wishlist")
    public String wishlist(HttpSession session, Model model) {
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) return "redirect:/login";
        List<WishlistItem> items = wishlistRepo.findByUserId(userId);
        model.addAttribute("wishlistItems", items);
        model.addAttribute("userName", session.getAttribute("userName"));
        model.addAttribute("userId", userId);
        model.addAttribute("cartCount", cartRepo.findByUserId(userId).size());
        model.addAttribute("wishlistCount", items.size());
        return "wishlist";
    }

    @PostMapping("/wishlist/toggle")
    public ResponseEntity<Map<String, Object>> toggle(@RequestParam Long productId,
                                                       HttpSession session) {
        Map<String, Object> resp = new HashMap<>();
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) {
            resp.put("success", false); resp.put("message", "Please login");
            return ResponseEntity.ok(resp);
        }
        Optional<WishlistItem> existing = wishlistRepo.findByUserIdAndProductId(userId, productId);
        boolean added;
        if (existing.isPresent()) {
            wishlistRepo.delete(existing.get());
            added = false;
        } else {
            WishlistItem wi = new WishlistItem();
            wi.setUserId(userId);
            wi.setProductId(productId);
            wishlistRepo.save(wi);
            added = true;
        }
        long count = wishlistRepo.countByUserId(userId);
        resp.put("success", true);
        resp.put("added", added);
        resp.put("wishlistCount", count);
        resp.put("message", added ? "Added to wishlist!" : "Removed from wishlist!");
        return ResponseEntity.ok(resp);
    }

    @PostMapping("/wishlist/remove")
    public ResponseEntity<Map<String, Object>> remove(@RequestParam Long productId,
                                                       HttpSession session) {
        Map<String, Object> resp = new HashMap<>();
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) { resp.put("success", false); return ResponseEntity.ok(resp); }
        wishlistRepo.deleteByUserIdAndProductId(userId, productId);
        long count = wishlistRepo.countByUserId(userId);
        resp.put("success", true);
        resp.put("wishlistCount", count);
        return ResponseEntity.ok(resp);
    }
}
