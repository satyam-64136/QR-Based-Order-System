let cart = [];
let cartCount = 0;

document.addEventListener('DOMContentLoaded', function() {
  updateCartCount();
});

function addToCart(name, price) {
  cart.push({ name, price });
  cartCount++;
  updateCartCount();
  updateCartUI();
}

function updateCartCount() {
  document.getElementById('cart-count').textContent = cartCount;
}

function updateCartUI() {
  const cartItemsElement = document.getElementById('cart-items');
  const cartTotalElement = document.getElementById('cart-total');

  cartItemsElement.innerHTML = '';
  let total = 0;

  cart.forEach(item => {
    const div = document.createElement('div');
    div.className = 'cart-item';
    div.innerHTML = `<span>${item.name}</span><span>₹${item.price}</span>`;
    cartItemsElement.appendChild(div);
    total += item.price;
  });

  cartTotalElement.textContent = total.toFixed(2);
}

function toggleCart() {
  const cartSidebar = document.querySelector('.cart-sidebar');
  cartSidebar.classList.toggle('active');
}

function openPaymentModal() {
  const modal = document.getElementById('payment-modal');
  modal.style.display = 'block';
}

function closePaymentModal() {
  const modal = document.getElementById('payment-modal');
  modal.style.display = 'none';
}

function selectPaymentMethod(method) {
  const upiDetails = document.getElementById('upi-details');
  const cashDetails = document.getElementById('cash-details');

  upiDetails.style.display = 'none';
  cashDetails.style.display = 'none';

  if (method === 'upi') {
    upiDetails.style.display = 'block';
  } else if (method === 'cash') {
    cashDetails.style.display = 'block';
  }
}

function placeOrder() {
  if (cart.length === 0) {
    alert("Your cart is empty!");
    return;
  }

  // Get table number from URL (e.g., /menu/1)
  const pathParts = window.location.pathname.split('/');
  const tableNumber = pathParts[pathParts.length - 1];

  fetch('/place_order', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      items: cart,
      total: cart.reduce((sum, item) => sum + item.price, 0),
      table_number: tableNumber
    })
  })
  .then(response => response.json())
  .then(data => {
    if (data.success) {
      alert(`Order placed successfully! Your order ID is ${data.order_id}.`);
      cart = [];
      cartCount = 0;
      updateCartCount();
      updateCartUI();
      closePaymentModal();
    } else {
      alert("Error placing order: " + data.error);
    }
  })
  .catch(error => {
    alert("Error placing order: " + error);
  });
}

// Close the payment modal when clicking outside of it
window.onclick = function(event) {
  const modal = document.getElementById('payment-modal');
  if (event.target === modal) {
    closePaymentModal();
  }
}
