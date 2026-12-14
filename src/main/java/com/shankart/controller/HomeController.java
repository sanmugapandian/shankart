package com.shankart.controller;

import com.shankart.model.*;
import com.shankart.repository.*;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@Controller
public class HomeController {

    @Autowired private CategoryRepository categoryRepo;
    @Autowired private ProductRepository productRepo;
    @Autowired private CartRepository cartRepo;
    @Autowired private WishlistRepository wishlistRepo;

    @GetMapping("/")
    public String index(HttpSession session, Model model) {
        List<Category> categories = categoryRepo.findAll();
        List<Product> featured = productRepo.findFeatured();
        if (featured.size() > 8) featured = featured.subList(0, 8);

        model.addAttribute("categories", categories);
        model.addAttribute("featured", featured);
        addSessionAttrs(session, model);
        return "index";
    }

    // Helper used by all controllers that render templates
    private void addSessionAttrs(HttpSession session, Model model) {
        Long userId = (Long) session.getAttribute("userId");
        model.addAttribute("userName", session.getAttribute("userName"));
        model.addAttribute("userId", userId);
        if (userId != null) {
            model.addAttribute("cartCount", cartRepo.findByUserId(userId).size());
            model.addAttribute("wishlistCount", wishlistRepo.countByUserId(userId));
        } else {
            model.addAttribute("cartCount", 0);
            model.addAttribute("wishlistCount", 0);
        }
    }
}
