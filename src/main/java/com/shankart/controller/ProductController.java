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
public class ProductController {

    @Autowired private ProductRepository productRepo;
    @Autowired private CategoryRepository categoryRepo;
    @Autowired private CartRepository cartRepo;
    @Autowired private WishlistRepository wishlistRepo;

    @GetMapping("/products")
    public String products(@RequestParam(required = false) Long category,
                           @RequestParam(required = false) String search,
                           @RequestParam(required = false) String sort,
                           HttpSession session, Model model) {
        List<Product> products = productRepo.findByFilters(category, search);

        // Sorting
        if ("price_asc".equals(sort)) {
            products.sort((a, b) -> a.getPrice().compareTo(b.getPrice()));
        } else if ("price_desc".equals(sort)) {
            products.sort((a, b) -> b.getPrice().compareTo(a.getPrice()));
        } else if ("name".equals(sort)) {
            products.sort((a, b) -> a.getName().compareToIgnoreCase(b.getName()));
        }

        List<Category> categories = categoryRepo.findAll();
        model.addAttribute("products", products);
        model.addAttribute("categories", categories);
        model.addAttribute("selectedCategory", category);
        model.addAttribute("searchQuery", search);
        model.addAttribute("sortOrder", sort);
        addSessionAttrs(session, model);
        return "products";
    }

    @GetMapping("/product/{id}")
    public String productDetail(@PathVariable Long id, HttpSession session, Model model) {
        Product p = productRepo.findById(id).orElse(null);
        if (p == null) return "redirect:/products";

        List<Product> related = productRepo.findByCategoryId(p.getCategoryId());
        related.removeIf(pr -> pr.getId().equals(id));
        if (related.size() > 4) related = related.subList(0, 4);

        Long userId = (Long) session.getAttribute("userId");
        boolean inWishlist = userId != null && wishlistRepo.findByUserIdAndProductId(userId, id).isPresent();

        model.addAttribute("product", p);
        model.addAttribute("related", related);
        model.addAttribute("inWishlist", inWishlist);
        addSessionAttrs(session, model);
        return "product-detail";
    }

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
