package com.shankart.controller;

import com.shankart.model.*;
import com.shankart.repository.*;
import jakarta.servlet.http.HttpSession;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import java.math.BigDecimal;
import java.util.*;

@Controller
public class PaymentController {

    @Autowired private CartRepository cartRepo;
    @Autowired private ProductRepository productRepo;
    @Autowired private OrderRepository orderRepo;
    @Autowired private OrderItemRepository orderItemRepo;
    @Autowired private WishlistRepository wishlistRepo;

    // ── Payment page (from Cart) ───────────────────────────────────────────────
    @GetMapping("/payment")
    public String paymentPage(@RequestParam(required = false) Long productId,
                               @RequestParam(required = false, defaultValue = "1") Integer qty,
                               @RequestParam(required = false) BigDecimal discount,
                               @RequestParam(required = false) String coupon,
                               HttpSession session, Model model) {
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) return "redirect:/login";

        List<CartItem> cartItems;
        BigDecimal subtotal;

        if (productId != null) {
            // Buy Now — single product, bypass cart
            Product p = productRepo.findById(productId).orElse(null);
            if (p == null) return "redirect:/products";
            CartItem tmp = new CartItem();
            tmp.setProductId(productId);
            tmp.setQuantity(qty);
            tmp.setPrice(p.getEffectivePrice());
            tmp.setProduct(p);
            cartItems = Collections.singletonList(tmp);
            subtotal = p.getEffectivePrice().multiply(BigDecimal.valueOf(qty));
        } else {
            cartItems = cartRepo.findByUserId(userId);
            if (cartItems.isEmpty()) return "redirect:/cart";
            subtotal = cartItems.stream()
                .map(i -> i.getProduct().getEffectivePrice().multiply(BigDecimal.valueOf(i.getQuantity())))
                .reduce(BigDecimal.ZERO, BigDecimal::add);
        }

        if (discount == null) discount = BigDecimal.ZERO;
        BigDecimal delivery = subtotal.compareTo(new BigDecimal("499")) >= 0 ? BigDecimal.ZERO : new BigDecimal("49");
        BigDecimal grandTotal = subtotal.subtract(discount).add(delivery);

        model.addAttribute("cartItems", cartItems);
        model.addAttribute("subtotal", subtotal);
        model.addAttribute("discount", discount);
        model.addAttribute("delivery", delivery);
        model.addAttribute("grandTotal", grandTotal);
        model.addAttribute("couponCode", coupon);
        model.addAttribute("buyNowProductId", productId);
        model.addAttribute("buyNowQty", qty);
        model.addAttribute("userName", session.getAttribute("userName"));
        model.addAttribute("userId", userId);
        model.addAttribute("cartCount", cartRepo.findByUserId(userId).size());
        model.addAttribute("wishlistCount", wishlistRepo.countByUserId(userId));
        return "payment";
    }

    // ── Process Payment ────────────────────────────────────────────────────────
    @PostMapping("/process-payment")
    public String processPayment(@RequestParam String paymentMethod,
                                  @RequestParam String address,
                                  @RequestParam BigDecimal grandTotal,
                                  @RequestParam(required = false) Long buyNowProductId,
                                  @RequestParam(required = false, defaultValue = "1") Integer buyNowQty,
                                  @RequestParam(required = false) String couponCode,
                                  HttpSession session,
                                  RedirectAttributes ra) {
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) return "redirect:/login";

        // Build order number
        String orderNum = "SK" + System.currentTimeMillis();

        Order order = new Order();
        order.setOrderNumber(orderNum);
        order.setUserId(userId);
        order.setTotalAmount(grandTotal);
        order.setPaymentMethod(paymentMethod);
        order.setShippingAddress(address);
        order.setStatus("Confirmed");
        orderRepo.save(order);

        if (buyNowProductId != null) {
            Product p = productRepo.findById(buyNowProductId).orElse(null);
            if (p != null) {
                OrderItem oi = new OrderItem(order.getId(), buyNowProductId, buyNowQty, p.getEffectivePrice());
                orderItemRepo.save(oi);
            }
        } else {
            List<CartItem> items = cartRepo.findByUserId(userId);
            for (CartItem ci : items) {
                OrderItem oi = new OrderItem(order.getId(), ci.getProductId(), ci.getQuantity(), ci.getProduct().getEffectivePrice());
                orderItemRepo.save(oi);
            }
            cartRepo.deleteByUserId(userId);
        }

        ra.addFlashAttribute("orderNumber", orderNum);
        ra.addFlashAttribute("grandTotal", grandTotal);
        ra.addFlashAttribute("paymentMethod", paymentMethod);
        return "redirect:/checkout-success";
    }

    @GetMapping("/checkout-success")
    public String checkoutSuccess(HttpSession session, Model model) {
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) return "redirect:/login";
        model.addAttribute("userName", session.getAttribute("userName"));
        model.addAttribute("userId", userId);
        model.addAttribute("cartCount", cartRepo.findByUserId(userId).size());
        model.addAttribute("wishlistCount", wishlistRepo.countByUserId(userId));
        return "checkout-success";
    }
}
