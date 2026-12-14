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

import java.util.Optional;

@Controller
public class UserController {

    @Autowired private UserRepository userRepo;
    @Autowired private CartRepository cartRepo;
    @Autowired private WishlistRepository wishlistRepo;
    @Autowired private BCryptPasswordEncoder encoder;

    // ── Register ──────────────────────────────────────────────────────────────
    @GetMapping("/register")
    public String registerForm() { return "register"; }

    @PostMapping("/register")
    public String register(@RequestParam String name,
                           @RequestParam String email,
                           @RequestParam String password,
                           @RequestParam(required = false) String phone,
                           @RequestParam(required = false) String address,
                           RedirectAttributes ra) {
        if (userRepo.existsByEmail(email)) {
            ra.addFlashAttribute("error", "Email already registered. Please login.");
            return "redirect:/register";
        }
        User u = new User();
        u.setName(name);
        u.setEmail(email);
        u.setPassword(encoder.encode(password));
        u.setPhone(phone);
        u.setAddress(address);
        userRepo.save(u);
        ra.addFlashAttribute("success", "Registration successful! Please login.");
        return "redirect:/login";
    }

    // ── Login ─────────────────────────────────────────────────────────────────
    @GetMapping("/login")
    public String loginForm() { return "login"; }

    @PostMapping("/login")
    public String login(@RequestParam String email,
                        @RequestParam String password,
                        HttpSession session,
                        RedirectAttributes ra) {
        Optional<User> opt = userRepo.findByEmail(email);
        if (opt.isEmpty() || !encoder.matches(password, opt.get().getPassword())) {
            ra.addFlashAttribute("error", "Invalid email or password.");
            return "redirect:/login";
        }
        User u = opt.get();
        session.setAttribute("userId", u.getId());
        session.setAttribute("userName", u.getName());
        session.setAttribute("userEmail", u.getEmail());
        return "redirect:/";
    }

    // ── Logout ────────────────────────────────────────────────────────────────
    @GetMapping("/logout")
    public String logout(HttpSession session) {
        session.invalidate();
        return "redirect:/";
    }

    // ── Profile ───────────────────────────────────────────────────────────────
    @GetMapping("/profile")
    public String profile(HttpSession session, Model model) {
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) return "redirect:/login";
        User u = userRepo.findById(userId).orElseThrow();
        model.addAttribute("user", u);
        model.addAttribute("cartCount", cartRepo.findByUserId(userId).size());
        model.addAttribute("wishlistCount", wishlistRepo.countByUserId(userId));
        return "profile";
    }

    @PostMapping("/profile/update")
    public String updateProfile(@RequestParam String name,
                                @RequestParam(required = false) String phone,
                                @RequestParam(required = false) String address,
                                HttpSession session,
                                RedirectAttributes ra) {
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) return "redirect:/login";
        User u = userRepo.findById(userId).orElseThrow();
        u.setName(name);
        u.setPhone(phone);
        u.setAddress(address);
        userRepo.save(u);
        session.setAttribute("userName", name);
        ra.addFlashAttribute("success", "Profile updated successfully!");
        return "redirect:/profile";
    }

    @PostMapping("/profile/change-password")
    public String changePassword(@RequestParam String currentPassword,
                                 @RequestParam String newPassword,
                                 HttpSession session,
                                 RedirectAttributes ra) {
        Long userId = (Long) session.getAttribute("userId");
        if (userId == null) return "redirect:/login";
        User u = userRepo.findById(userId).orElseThrow();
        if (!encoder.matches(currentPassword, u.getPassword())) {
            ra.addFlashAttribute("error", "Current password is incorrect.");
            return "redirect:/profile";
        }
        u.setPassword(encoder.encode(newPassword));
        userRepo.save(u);
        ra.addFlashAttribute("success", "Password changed successfully!");
        return "redirect:/profile";
    }
}
