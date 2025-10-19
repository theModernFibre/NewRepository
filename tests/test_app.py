"""
Integration Tests for Flask Application
Tests all routes and end-to-end workflows
"""

import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app_improved import app, cart, users, orders, BOOKS
from models import User, Book


class TestFlaskRoutes(unittest.TestCase):
    """Integration tests for Flask application routes"""
    
    def setUp(self):
        """Set up test client and fixtures before each test"""
        self.app = app
        self.app.config['TESTING'] = True
        self.app.config['WTF_CSRF_ENABLED'] = False
        self.client = self.app.test_client()
        
        # Clear cart and session before each test
        cart.clear()
        
        # Create test user
        self.test_user = User("testuser@example.com", "testpass123", "Test User", "123 Test St")
        users["testuser@example.com"] = self.test_user
    
    def tearDown(self):
        """Clean up after each test"""
        cart.clear()
        # Remove test user if exists
        if "testuser@example.com" in users:
            del users["testuser@example.com"]


class TestIndexRoute(TestFlaskRoutes):
    """Test cases for index/home page"""
    
    def test_index_page_loads(self):
        """Test that index page loads successfully"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Bookstore', response.data)
    
    def test_index_displays_books(self):
        """Test that books are displayed on index page"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        # Check if book titles appear
        for book in BOOKS:
            self.assertIn(book.title.encode(), response.data)
    
    def test_index_logged_out(self):
        """Test index page when user is logged out"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Login', response.data)


class TestCartRoutes(TestFlaskRoutes):
    """Test cases for cart-related routes"""
    
    def test_add_to_cart_valid_book(self):
        """Test adding a valid book to cart"""
        response = self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '2'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(cart.get_total_items(), 2)
    
    def test_add_to_cart_invalid_book(self):
        """Test adding a non-existent book"""
        response = self.client.post('/add-to-cart', data={
            'title': 'Nonexistent Book',
            'quantity': '1'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(cart.is_empty())
    
    def test_add_to_cart_no_quantity(self):
        """Test adding book without quantity (should default to 1)"""
        response = self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(cart.get_total_items(), 1)
    
    def test_add_to_cart_invalid_quantity(self):
        """Test adding book with invalid quantity (FIXED: should handle gracefully)"""
        # FIXED: Should handle invalid input gracefully instead of crashing
        response = self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': 'invalid'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)  # After following redirect
        self.assertIn(b'Invalid quantity', response.data)
    
    def test_view_cart_empty(self):
        """Test viewing empty cart"""
        response = self.client.get('/cart')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'empty', response.data.lower())
    
    def test_view_cart_with_items(self):
        """Test viewing cart with items"""
        # Add item to cart first
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '2'
        })
        
        response = self.client.get('/cart')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'The Great Gatsby', response.data)
    
    def test_remove_from_cart(self):
        """Test removing item from cart"""
        # Add item first
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '2'
        })
        
        # Remove item
        response = self.client.post('/remove-from-cart', data={
            'title': 'The Great Gatsby'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(cart.is_empty())
    
    def test_update_cart_quantity(self):
        """Test updating cart item quantity"""
        # Add item first
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '2'
        })
        
        # Update quantity
        response = self.client.post('/update-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '5'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(cart.get_total_items(), 5)
    
    def test_update_cart_quantity_to_zero(self):
        """Test updating cart quantity to zero (BUG: should remove item)"""
        # Add item first
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '2'
        })
        
        # Update to zero
        response = self.client.post('/update-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '0'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        # FIXED: Item should be removed when quantity is 0
        self.assertTrue(cart.is_empty())
    
    def test_clear_cart(self):
        """Test clearing entire cart"""
        # Add items first
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '2'
        })
        self.client.post('/add-to-cart', data={
            'title': '1984',
            'quantity': '1'
        })
        
        # Clear cart
        response = self.client.post('/clear-cart', follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertTrue(cart.is_empty())


class TestCheckoutRoutes(TestFlaskRoutes):
    """Test cases for checkout process"""
    
    def test_checkout_with_empty_cart(self):
        """Test checkout with empty cart should redirect"""
        response = self.client.get('/checkout', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        # Should be redirected to index
        self.assertIn(b'empty', response.data.lower())
    
    def test_checkout_with_items(self):
        """Test checkout page with items in cart"""
        # Add item first
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '2'
        })
        
        response = self.client.get('/checkout')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Checkout', response.data)
    
    def test_process_checkout_valid_data(self):
        """Test successful checkout process"""
        # Add item to cart
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '1'
        })
        
        # Process checkout
        response = self.client.post('/process-checkout', data={
            'name': 'Test User',
            'email': 'test@example.com',
            'address': '123 Test St',
            'city': 'Test City',
            'zip_code': '12345',
            'payment_method': 'credit_card',
            'card_number': '4532123456789012',
            'expiry_date': '12/25',
            'cvv': '123'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        # Cart should be cleared after successful checkout
        self.assertTrue(cart.is_empty())
    
    def test_process_checkout_missing_fields(self):
        """Test checkout with missing required fields"""
        # Add item to cart
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '1'
        })
        
        # Try checkout with missing fields
        response = self.client.post('/process-checkout', data={
            'name': 'Test User',
            'email': 'test@example.com'
            # Missing address, city, zip_code
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        # Cart should still have items
        self.assertFalse(cart.is_empty())
    
    def test_process_checkout_with_discount_code(self):
        """Test checkout with valid discount code"""
        # Add item to cart
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '1'
        })
        
        response = self.client.post('/process-checkout', data={
            'name': 'Test User',
            'email': 'test@example.com',
            'address': '123 Test St',
            'city': 'Test City',
            'zip_code': '12345',
            'payment_method': 'credit_card',
            'card_number': '4532123456789012',
            'expiry_date': '12/25',
            'cvv': '123',
            'discount_code': 'SAVE10'
        }, follow_redirects=True)
        
        # FIXED: Should apply discount and show confirmation page
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Order Confirmed', response.data)
        # Check that discount was applied by looking at the total amount
        self.assertIn(b'$9.89', response.data)  # $10.99 - 10% = $9.89
    
    def test_process_checkout_invalid_discount_code(self):
        """Test checkout with invalid discount code"""
        # Add item to cart
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '1'
        })
        
        response = self.client.post('/process-checkout', data={
            'name': 'Test User',
            'email': 'test@example.com',
            'address': '123 Test St',
            'city': 'Test City',
            'zip_code': '12345',
            'payment_method': 'credit_card',
            'card_number': '4532123456789012',
            'expiry_date': '12/25',
            'cvv': '123',
            'discount_code': 'INVALID'
        }, follow_redirects=True)
        
        # FIXED: Should process checkout without discount and show confirmation page
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Order Confirmed', response.data)
        # Check that no discount was applied by looking at the full amount
        self.assertIn(b'$10.99', response.data)  # Full price without discount
    
    def test_process_checkout_case_insensitive_discount(self):
        """Test discount code case sensitivity (BUG: should be case-insensitive)"""
        # Add item to cart
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '1'
        })
        
        response = self.client.post('/process-checkout', data={
            'name': 'Test User',
            'email': 'test@example.com',
            'address': '123 Test St',
            'city': 'Test City',
            'zip_code': '12345',
            'payment_method': 'credit_card',
            'card_number': '4532123456789012',
            'expiry_date': '12/25',
            'cvv': '123',
            'discount_code': 'save10'  # lowercase
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        # FIXED: Should apply discount regardless of case and show confirmation page
        self.assertIn(b'Order Confirmed', response.data)
        # Check that discount was applied by looking at the discounted amount
        self.assertIn(b'$9.89', response.data)  # $10.99 - 10% = $9.89
    
    def test_process_checkout_failed_payment(self):
        """Test checkout with card ending in 1111 (should fail)"""
        # Add item to cart
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '1'
        })
        
        response = self.client.post('/process-checkout', data={
            'name': 'Test User',
            'email': 'test@example.com',
            'address': '123 Test St',
            'city': 'Test City',
            'zip_code': '12345',
            'payment_method': 'credit_card',
            'card_number': '4532123456781111',
            'expiry_date': '12/25',
            'cvv': '123'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Payment failed', response.data)
        # Cart should still have items
        self.assertFalse(cart.is_empty())


class TestUserAuthentication(TestFlaskRoutes):
    """Test cases for user authentication"""
    
    def test_register_new_user(self):
        """Test user registration with valid data"""
        response = self.client.post('/register', data={
            'email': 'newuser@example.com',
            'password': 'password123',
            'name': 'New User',
            'address': '456 New St'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertIn('newuser@example.com', users)
    
    def test_register_missing_fields(self):
        """Test registration with missing required fields"""
        response = self.client.post('/register', data={
            'email': 'newuser@example.com'
            # Missing password and name
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertNotIn('newuser@example.com', users)
    
    def test_register_duplicate_email(self):
        """Test registration with existing email"""
        response = self.client.post('/register', data={
            'email': 'testuser@example.com',  # Already exists
            'password': 'password123',
            'name': 'Duplicate User'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'already exists', response.data)
    
    def test_register_case_insensitive_email(self):
        """Test registration with different case email (BUG: should be case-insensitive)"""
        response = self.client.post('/register', data={
            'email': 'TestUser@example.com',  # Different case
            'password': 'password123',
            'name': 'Case Test User'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        # FIXED: Should detect duplicate email regardless of case
        self.assertIn(b'already exists', response.data)
        self.assertNotIn('TestUser@example.com', users)  # Should not be added
    
    def test_login_valid_credentials(self):
        """Test login with valid credentials"""
        with self.client.session_transaction() as sess:
            # Clear any existing session
            sess.clear()
        
        response = self.client.post('/login', data={
            'email': 'testuser@example.com',
            'password': 'testpass123'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Logged in successfully', response.data)
    
    def test_login_invalid_email(self):
        """Test login with invalid email"""
        response = self.client.post('/login', data={
            'email': 'nonexistent@example.com',
            'password': 'password123'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Invalid', response.data)
    
    def test_login_invalid_password(self):
        """Test login with invalid password"""
        response = self.client.post('/login', data={
            'email': 'testuser@example.com',
            'password': 'wrongpassword'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Invalid', response.data)
    
    def test_logout(self):
        """Test user logout"""
        # Login first
        with self.client.session_transaction() as sess:
            sess['user_email'] = 'testuser@example.com'
        
        response = self.client.get('/logout', follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Logged out', response.data)
    
    def test_account_page_requires_login(self):
        """Test that account page requires login"""
        response = self.client.get('/account', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'log in', response.data.lower())
    
    def test_account_page_logged_in(self):
        """Test account page when logged in"""
        with self.client.session_transaction() as sess:
            sess['user_email'] = 'testuser@example.com'
        
        response = self.client.get('/account')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Account', response.data)
    
    def test_update_profile(self):
        """Test updating user profile"""
        with self.client.session_transaction() as sess:
            sess['user_email'] = 'testuser@example.com'
        
        response = self.client.post('/update-profile', data={
            'name': 'Updated Name',
            'address': '789 Updated St'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.test_user.name, 'Updated Name')
        self.assertEqual(self.test_user.address, '789 Updated St')
    
    def test_update_password(self):
        """Test updating user password"""
        with self.client.session_transaction() as sess:
            sess['user_email'] = 'testuser@example.com'
        
        response = self.client.post('/update-profile', data={
            'name': 'Test User',
            'address': '123 Test St',
            'new_password': 'newpassword123'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.test_user.password, 'newpassword123')


class TestOrderConfirmation(TestFlaskRoutes):
    """Test cases for order confirmation"""
    
    def test_order_confirmation_valid_order(self):
        """Test viewing order confirmation with valid order ID"""
        # Create a test order first
        from models import Order, CartItem
        book = BOOKS[0]
        cart_item = CartItem(book, 1)
        
        order = Order(
            order_id="TEST123",
            user_email="test@example.com",
            items=[cart_item],
            shipping_info={"name": "Test", "address": "123 Test St"},
            payment_info={"method": "credit_card", "transaction_id": "TXN123"},
            total_amount=10.99
        )
        orders["TEST123"] = order
        
        response = self.client.get('/order-confirmation/TEST123')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'TEST123', response.data)
        
        # Clean up
        del orders["TEST123"]
    
    def test_order_confirmation_invalid_order(self):
        """Test viewing order confirmation with invalid order ID"""
        response = self.client.get('/order-confirmation/INVALID', follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'not found', response.data.lower())


class TestEndToEndWorkflow(TestFlaskRoutes):
    """End-to-end integration tests"""
    
    def test_complete_shopping_workflow(self):
        """Test complete workflow: browse -> add to cart -> checkout -> order"""
        # 1. Browse homepage
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        
        # 2. Add item to cart
        response = self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '2'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        
        # 3. View cart
        response = self.client.get('/cart')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'The Great Gatsby', response.data)
        
        # 4. Go to checkout
        response = self.client.get('/checkout')
        self.assertEqual(response.status_code, 200)
        
        # 5. Complete checkout
        response = self.client.post('/process-checkout', data={
            'name': 'Test User',
            'email': 'test@example.com',
            'address': '123 Test St',
            'city': 'Test City',
            'zip_code': '12345',
            'payment_method': 'credit_card',
            'card_number': '4532123456789012',
            'expiry_date': '12/25',
            'cvv': '123'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'confirmed', response.data.lower())
        
        # 6. Verify cart is empty
        self.assertTrue(cart.is_empty())
    
    def test_user_registration_to_order(self):
        """Test workflow: register -> login -> shop -> checkout"""
        # 1. Register new user
        response = self.client.post('/register', data={
            'email': 'workflow@example.com',
            'password': 'password123',
            'name': 'Workflow User',
            'address': '123 Workflow St'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        
        # 2. Add item to cart (user is auto-logged in after registration)
        response = self.client.post('/add-to-cart', data={
            'title': '1984',
            'quantity': '1'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        
        # 3. Complete checkout
        response = self.client.post('/process-checkout', data={
            'name': 'Workflow User',
            'email': 'workflow@example.com',
            'address': '123 Workflow St',
            'city': 'Test City',
            'zip_code': '12345',
            'payment_method': 'credit_card',
            'card_number': '4532123456789012',
            'expiry_date': '12/25',
            'cvv': '123'
        }, follow_redirects=True)
        
        self.assertEqual(response.status_code, 200)
        
        # 4. Verify user has order in history
        user = users['workflow@example.com']
        self.assertEqual(len(user.orders), 1)
        
        # Clean up
        del users['workflow@example.com']


if __name__ == '__main__':
    unittest.main()

