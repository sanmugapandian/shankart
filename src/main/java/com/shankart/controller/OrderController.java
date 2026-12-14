package com.shankart.controller;

import com.shankart.model.*;
import com.shankart.repository.*;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import java.util.List;

@Controller
public class OrderController {

    @Autowired private OrderRepository orderRepo;
    @Autowired private CartRepository cartRepo;
    @Autowired private WishlistRepository wishlistRepo;

    @GetMapping("/orders")
    public String orders(HttpSession session, Model model) {
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) return "redirect:/login";
        List<Order> orders = orderRepo.findByUserIdOrderByOrderDateDesc(userId);
        model.addAttribute("orders", orders);
        model.addAttribute("userName", session.getAttribute("userName"));
        model.addAttribute("userId", userId);
        model.addAttribute("cartCount", cartRepo.findByUserId(userId).size());
        model.addAttribute("wishlistCount", wishlistRepo.countByUserId(userId));
        return "orders";
    }

    @PostMapping("/orders/cancel/{id}")
    public String cancelOrder(@PathVariable Long id,
                               HttpSession session,
                               RedirectAttributes ra) {
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) return "redirect:/login";
        Order order = orderRepo.findById(id).orElse(null);
        if (order != null && order.getUserId().equals(userId) && "Confirmed".equals(order.getStatus())) {
            order.setStatus("Cancelled");
            orderRepo.save(order);
            ra.addFlashAttribute("success", "Order " + order.getOrderNumber() + " has been cancelled.");
        } else {
            ra.addFlashAttribute("error", "Cannot cancel this order.");
        }
        return "redirect:/orders";
    }
}
