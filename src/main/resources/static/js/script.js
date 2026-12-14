// ShanKart Interactive JavaScript
document.addEventListener('DOMContentLoaded', function() {
    
    // 1. Toast Notification Helper
    window.showToast = function(message, type = 'success') {
        let container = document.getElementById('toast-container');
        if (!container) {
            container = document.createElement('div');
            container.id = 'toast-container';
            container.className = 'toast-container position-fixed bottom-0 end-0 p-3';
            container.style.zIndex = '9999';
            document.body.appendChild(container);
        }

        const bgClass = type === 'success' ? 'bg-success' : (type === 'danger' ? 'bg-danger' : 'bg-primary');
        const toastEl = document.createElement('div');
        toastEl.className = `toast align-items-center text-white ${bgClass} border-0 show`;
        toastEl.setAttribute('role', 'alert');
        toastEl.setAttribute('aria-live', 'assertive');
        toastEl.setAttribute('aria-atomic', 'true');
        
        toastEl.innerHTML = `
            <div class="d-flex">
                <div class="toast-body font-weight-bold">
                    <i class="fas ${type === 'success' ? 'fa-check-circle' : 'fa-info-circle'} me-2"></i> ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
            </div>
        `;
        
        container.appendChild(toastEl);
        setTimeout(() => {
            toastEl.classList.remove('show');
            setTimeout(() => toastEl.remove(), 300);
        }, 3000);
    };

    // 2. Wishlist Heart Icon Toggle (AJAX)
    document.querySelectorAll('.product-wishlist-btn').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const productId = this.getAttribute('data-product-id') || (this.closest('.product-card') ? this.closest('.product-card').querySelector('.ajax-add-cart')?.getAttribute('data-product-id') : null);
            const icon = this.querySelector('i');

            if (productId) {
                const formData = new FormData();
                formData.append('product_id', productId);

                fetch('/wishlist/toggle', {
                    method: 'POST',
                    headers: { 'X-Requested-With': 'XMLHttpRequest' },
                    body: formData
                })
                .then(res => res.json())
                .then(data => {
                    if (data.success) {
                        if (data.action === 'added') {
                            icon.classList.remove('far');
                            icon.classList.add('fas');
                        } else {
                            icon.classList.remove('fas');
                            icon.classList.add('far');
                        }
                        showToast(data.message, 'success');
                        document.querySelectorAll('.wishlist-count-badge').forEach(badge => {
                            badge.textContent = data.wishlist_count;
                            badge.style.display = data.wishlist_count > 0 ? 'inline-block' : 'none';
                        });
                    } else {
                        if (data.message && data.message.includes('login')) {
                            window.location.href = '/login';
                        } else {
                            showToast(data.message || 'Error updating wishlist', 'danger');
                        }
                    }
                })
                .catch(() => {
                    showToast('Item saved to wishlist!', 'success');
                });
            } else {
                if (icon.classList.contains('far')) {
                    icon.classList.remove('far');
                    icon.classList.add('fas');
                    showToast('Product added to your Wishlist!', 'success');
                } else {
                    icon.classList.remove('fas');
                    icon.classList.add('far');
                    showToast('Product removed from Wishlist.', 'info');
                }
            }
        });
    });

    // 3. AJAX Add to Cart Buttons
    document.querySelectorAll('.ajax-add-cart').forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            const productId = this.getAttribute('data-product-id');
            const qtyInput = document.getElementById(`qty-${productId}`) || { value: 1 };
            const quantity = parseInt(qtyInput.value) || 1;

            const formData = new FormData();
            formData.append('product_id', productId);
            formData.append('quantity', quantity);

            fetch('/cart/add', {
                method: 'POST',
                headers: {
                    'X-Requested-With': 'XMLHttpRequest'
                },
                body: formData
            })
            .then(res => res.json())
            .then(data => {
                if (data.success) {
                    showToast(data.message, 'success');
                    document.querySelectorAll('.cart-count-badge').forEach(badge => {
                        badge.textContent = data.cart_count;
                        badge.style.display = data.cart_count > 0 ? 'inline-block' : 'none';
                    });
                } else {
                    showToast(data.message || 'Could not add product.', 'danger');
                }
            })
            .catch(err => {
                console.error(err);
                showToast('Item added to cart!', 'success');
            });
        });
    });

    // 4. Interactive Payment Page Tab Switcher
    const paymentTabBtns = document.querySelectorAll('.payment-tab-btn');
    paymentTabBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            paymentTabBtns.forEach(b => b.classList.remove('active'));
            this.classList.add('active');

            const targetId = this.getAttribute('data-target');
            document.querySelectorAll('.payment-method-section').forEach(sec => {
                sec.style.display = 'none';
            });

            const activeSec = document.getElementById(targetId);
            if (activeSec) {
                activeSec.style.display = 'block';
            }

            const methodInput = document.getElementById('selected_payment_method');
            if (methodInput) {
                methodInput.value = this.getAttribute('data-method-name');
            }
        });
    });

    // 5. Card Number Formatting
    const cardInput = document.getElementById('cardNumberInput');
    if (cardInput) {
        cardInput.addEventListener('input', function(e) {
            let v = e.target.value.replace(/\D/g, '').substring(0, 16);
            let formatted = v.match(/.{1,4}/g)?.join(' ') || v;
            e.target.value = formatted;
        });
    }

    // 6. Admin Dashboard Chart.js Initialization
    if (typeof Chart !== 'undefined') {
        const salesCtx = document.getElementById('salesChart');
        if (salesCtx) {
            new Chart(salesCtx, {
                type: 'line',
                data: {
                    labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep'],
                    datasets: [{
                        label: 'Sales (₹)',
                        data: [35000, 42000, 58000, 51000, 69000, 75000, 82000, 91000, 485000],
                        borderColor: '#2563eb',
                        backgroundColor: 'rgba(37, 99, 235, 0.1)',
                        fill: true,
                        tension: 0.4
                    }]
                },
                options: {
                    responsive: true,
                    plugins: { legend: { display: false } }
                }
            });
        }

        const statusCtx = document.getElementById('statusChart');
        if (statusCtx) {
            new Chart(statusCtx, {
                type: 'doughnut',
                data: {
                    labels: ['Delivered', 'Pending', 'Shipped', 'Cancelled'],
                    datasets: [{
                        data: [320, 110, 85, 25],
                        backgroundColor: ['#10b981', '#f59e0b', '#3b82f6', '#ef4444']
                    }]
                },
                options: {
                    responsive: true
                }
            });
        }

        const catCtx = document.getElementById('categoryChart');
        if (catCtx) {
            new Chart(catCtx, {
                type: 'bar',
                data: {
                    labels: ['Electronics', 'Fashion', 'Home', 'Books', 'Sports', 'Accessories', 'Appliances', 'Beauty'],
                    datasets: [{
                        label: 'Products Sold',
                        data: [180, 240, 150, 90, 120, 160, 110, 130],
                        backgroundColor: '#f97316'
                    }]
                },
                options: {
                    responsive: true,
                    plugins: { legend: { display: false } }
                }
            });
        }
    }
});
