"""
Unit Tests for Models
Tests all model classes: Book, Cart, CartItem, User, Order, PaymentGateway, EmailService
"""

import unittest
import sys
import os
from io import StringIO
from datetime import datetime

# Add parent directory to path to import models
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models_improved import Book, Cart, CartItem, User, Order, PaymentGateway, EmailService


class TestBook(unittest.TestCase):
    """Test cases for Book class"""
    
    def test_book_initialization(self):
        """Test book object creation with valid data"""
        book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
        self.assertEqual(book.title, "Test Book")
        self.assertEqual(book.category, "Fiction")
        self.assertEqual(book.price, 10.99)
        self.assertEqual(book.image, "/images/test.jpg")
    
    def test_book_with_zero_price(self):
        """Test book with zero price"""
        book = Book("Free Book", "Fiction", 0.0, "/images/test.jpg")
        self.assertEqual(book.price, 0.0)
    
    def test_book_with_negative_price(self):
        """Test book with negative price (edge case)"""
        book = Book("Discounted Book", "Fiction", -5.99, "/images/test.jpg")
        self.assertEqual(book.price, -5.99)


class TestCartItem(unittest.TestCase):
    """Test cases for CartItem class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
    
    def test_cart_item_initialization(self):
        """Test cart item creation"""
        cart_item = CartItem(self.book, 2)
        self.assertEqual(cart_item.book, self.book)
        self.assertEqual(cart_item.quantity, 2)
    
    def test_cart_item_default_quantity(self):
        """Test cart item with default quantity"""
        cart_item = CartItem(self.book)
        self.assertEqual(cart_item.quantity, 1)
    
    def test_cart_item_get_total_price(self):
        """Test total price calculation"""
        cart_item = CartItem(self.book, 3)
        expected_total = 10.99 * 3
        self.assertAlmostEqual(cart_item.get_total_price(), expected_total, places=2)
    
    def test_cart_item_zero_quantity(self):
        """Test cart item with zero quantity"""
        cart_item = CartItem(self.book, 0)
        self.assertEqual(cart_item.get_total_price(), 0.0)


class TestCart(unittest.TestCase):
    """Test cases for Cart class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.cart = Cart()
        self.book1 = Book("Book 1", "Fiction", 10.99, "/images/book1.jpg")
        self.book2 = Book("Book 2", "Science", 15.99, "/images/book2.jpg")
        self.book3 = Book("Book 3", "History", 12.49, "/images/book3.jpg")
    
    def test_cart_initialization(self):
        """Test cart starts empty"""
        self.assertTrue(self.cart.is_empty())
        self.assertEqual(len(self.cart.items), 0)
    
    def test_add_single_book(self):
        """Test adding a single book to cart"""
        self.cart.add_book(self.book1, 1)
        self.assertFalse(self.cart.is_empty())
        self.assertEqual(self.cart.get_total_items(), 1)
        self.assertIn(self.book1.title, self.cart.items)
    
    def test_add_multiple_books(self):
        """Test adding multiple different books"""
        self.cart.add_book(self.book1, 2)
        self.cart.add_book(self.book2, 1)
        self.assertEqual(self.cart.get_total_items(), 3)
        self.assertEqual(len(self.cart.items), 2)
    
    def test_add_same_book_twice(self):
        """Test adding same book increases quantity"""
        self.cart.add_book(self.book1, 2)
        self.cart.add_book(self.book1, 3)
        self.assertEqual(self.cart.items[self.book1.title].quantity, 5)
        self.assertEqual(self.cart.get_total_items(), 5)
    
    def test_remove_book(self):
        """Test removing a book from cart"""
        self.cart.add_book(self.book1, 2)
        self.cart.add_book(self.book2, 1)
        self.cart.remove_book(self.book1.title)
        self.assertNotIn(self.book1.title, self.cart.items)
        self.assertEqual(self.cart.get_total_items(), 1)
    
    def test_remove_nonexistent_book(self):
        """Test removing a book that doesn't exist"""
        self.cart.add_book(self.book1, 1)
        # Should not raise error
        self.cart.remove_book("Nonexistent Book")
        self.assertEqual(self.cart.get_total_items(), 1)
    
    def test_update_quantity(self):
        """Test updating book quantity"""
        self.cart.add_book(self.book1, 2)
        self.cart.update_quantity(self.book1.title, 5)
        self.assertEqual(self.cart.items[self.book1.title].quantity, 5)
    
    def test_update_quantity_to_zero(self):
        """Test updating quantity to zero (FIXED: should remove item)"""
        self.cart.add_book(self.book1, 2)
        self.cart.update_quantity(self.book1.title, 0)
        # FIXED: Item should be removed
        self.assertNotIn(self.book1.title, self.cart.items)
        self.assertTrue(self.cart.is_empty())
    
    def test_update_quantity_negative(self):
        """Test updating quantity to negative value (FIXED: should remove item)"""
        self.cart.add_book(self.book1, 2)
        self.cart.update_quantity(self.book1.title, -1)
        # FIXED: Item should be removed when quantity is negative
        self.assertNotIn(self.book1.title, self.cart.items)
        self.assertTrue(self.cart.is_empty())
    
    def test_get_total_price_empty_cart(self):
        """Test total price of empty cart"""
        self.assertEqual(self.cart.get_total_price(), 0.0)
    
    def test_get_total_price_single_book(self):
        """Test total price with single book"""
        self.cart.add_book(self.book1, 2)
        expected_total = 10.99 * 2
        self.assertAlmostEqual(self.cart.get_total_price(), expected_total, places=2)
    
    def test_get_total_price_multiple_books(self):
        """Test total price with multiple books"""
        self.cart.add_book(self.book1, 2)  # 10.99 * 2 = 21.98
        self.cart.add_book(self.book2, 1)  # 15.99 * 1 = 15.99
        expected_total = 21.98 + 15.99
        self.assertAlmostEqual(self.cart.get_total_price(), expected_total, places=2)
    
    def test_clear_cart(self):
        """Test clearing all items from cart"""
        self.cart.add_book(self.book1, 2)
        self.cart.add_book(self.book2, 1)
        self.cart.clear()
        self.assertTrue(self.cart.is_empty())
        self.assertEqual(len(self.cart.items), 0)
    
    def test_get_items(self):
        """Test getting list of cart items"""
        self.cart.add_book(self.book1, 2)
        self.cart.add_book(self.book2, 1)
        items = self.cart.get_items()
        self.assertEqual(len(items), 2)
        self.assertIsInstance(items, list)
    
    def test_is_empty_true(self):
        """Test is_empty returns True for empty cart"""
        self.assertTrue(self.cart.is_empty())
    
    def test_is_empty_false(self):
        """Test is_empty returns False for non-empty cart"""
        self.cart.add_book(self.book1, 1)
        self.assertFalse(self.cart.is_empty())


class TestUser(unittest.TestCase):
    """Test cases for User class"""
    
    def test_user_initialization(self):
        """Test user creation with all fields"""
        user = User("test@example.com", "password123", "Test User", "123 Test St")
        self.assertEqual(user.email, "test@example.com")
        self.assertEqual(user.password, "password123")
        self.assertEqual(user.name, "Test User")
        self.assertEqual(user.address, "123 Test St")
        self.assertEqual(len(user.orders), 0)
    
    def test_user_initialization_minimal(self):
        """Test user creation with minimal fields"""
        user = User("test@example.com", "password123")
        self.assertEqual(user.email, "test@example.com")
        self.assertEqual(user.password, "password123")
        self.assertEqual(user.name, "")
        self.assertEqual(user.address, "")
    
    def test_add_order(self):
        """Test adding order to user"""
        user = User("test@example.com", "password123")
        
        # Create mock order
        book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
        cart_item = CartItem(book, 1)
        order = Order(
            order_id="TEST123",
            user_email="test@example.com",
            items=[cart_item],
            shipping_info={"name": "Test", "address": "123 Test St"},
            payment_info={"method": "credit_card"},
            total_amount=10.99
        )
        
        user.add_order(order)
        self.assertEqual(len(user.orders), 1)
        self.assertEqual(user.orders[0].order_id, "TEST123")
    
    def test_add_multiple_orders(self):
        """Test adding multiple orders"""
        user = User("test@example.com", "password123")
        
        book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
        cart_item = CartItem(book, 1)
        
        for i in range(3):
            order = Order(
                order_id=f"TEST{i}",
                user_email="test@example.com",
                items=[cart_item],
                shipping_info={},
                payment_info={},
                total_amount=10.99
            )
            user.add_order(order)
        
        self.assertEqual(len(user.orders), 3)
    
    def test_get_order_history(self):
        """Test retrieving order history"""
        user = User("test@example.com", "password123")
        book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
        cart_item = CartItem(book, 1)
        
        order = Order(
            order_id="TEST123",
            user_email="test@example.com",
            items=[cart_item],
            shipping_info={},
            payment_info={},
            total_amount=10.99
        )
        
        user.add_order(order)
        history = user.get_order_history()
        
        self.assertEqual(len(history), 1)
        self.assertIsInstance(history, list)


class TestOrder(unittest.TestCase):
    """Test cases for Order class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
        self.cart_item = CartItem(self.book, 2)
        self.shipping_info = {
            "name": "Test User",
            "email": "test@example.com",
            "address": "123 Test St",
            "city": "Test City",
            "zip_code": "12345"
        }
        self.payment_info = {
            "method": "credit_card",
            "transaction_id": "TXN123456"
        }
    
    def test_order_initialization(self):
        """Test order creation"""
        order = Order(
            order_id="TEST123",
            user_email="test@example.com",
            items=[self.cart_item],
            shipping_info=self.shipping_info,
            payment_info=self.payment_info,
            total_amount=21.98
        )
        
        self.assertEqual(order.order_id, "TEST123")
        self.assertEqual(order.user_email, "test@example.com")
        self.assertEqual(len(order.items), 1)
        self.assertEqual(order.total_amount, 21.98)
        self.assertEqual(order.status, "Confirmed")
        self.assertIsInstance(order.order_date, datetime)
    
    def test_order_to_dict(self):
        """Test order serialization to dictionary"""
        order = Order(
            order_id="TEST123",
            user_email="test@example.com",
            items=[self.cart_item],
            shipping_info=self.shipping_info,
            payment_info=self.payment_info,
            total_amount=21.98
        )
        
        order_dict = order.to_dict()
        
        self.assertEqual(order_dict['order_id'], "TEST123")
        self.assertEqual(order_dict['user_email'], "test@example.com")
        self.assertEqual(order_dict['total_amount'], 21.98)
        self.assertEqual(order_dict['status'], "Confirmed")
        self.assertIn('order_date', order_dict)
        self.assertIn('items', order_dict)
        self.assertIn('shipping_info', order_dict)


class TestPaymentGateway(unittest.TestCase):
    """Test cases for PaymentGateway class"""
    
    def test_successful_payment(self):
        """Test successful payment processing"""
        payment_info = {
            "payment_method": "credit_card",
            "card_number": "4532123456789012",
            "expiry_date": "12/25",
            "cvv": "123"
        }
        
        result = PaymentGateway.process_payment(payment_info)
        
        self.assertTrue(result['success'])
        self.assertEqual(result['message'], 'Payment processed successfully')
        self.assertIsNotNone(result['transaction_id'])
        self.assertTrue(result['transaction_id'].startswith('TXN'))
    
    def test_failed_payment_card_ending_1111(self):
        """Test payment failure with card ending in 1111"""
        payment_info = {
            "payment_method": "credit_card",
            "card_number": "4532123456781111",
            "expiry_date": "12/25",
            "cvv": "123"
        }
        
        result = PaymentGateway.process_payment(payment_info)
        
        self.assertFalse(result['success'])
        self.assertIn('Payment failed', result['message'])
        self.assertIsNone(result['transaction_id'])
    
    def test_paypal_payment(self):
        """Test PayPal payment processing"""
        payment_info = {
            "payment_method": "paypal",
            "card_number": "",
            "expiry_date": "",
            "cvv": ""
        }
        
        result = PaymentGateway.process_payment(payment_info)
        
        # FIXED: PayPal should be validated and should fail
        self.assertFalse(result['success'])
        self.assertIn('message', result)
    
    def test_empty_card_number(self):
        """Test payment with empty card number"""
        payment_info = {
            "payment_method": "credit_card",
            "card_number": "",
            "expiry_date": "12/25",
            "cvv": "123"
        }
        
        result = PaymentGateway.process_payment(payment_info)
        
        # FIXED: Should fail with empty card number
        self.assertFalse(result['success'])
        self.assertIn('message', result)


class TestEmailService(unittest.TestCase):
    """Test cases for EmailService class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
        self.cart_item = CartItem(self.book, 2)
        self.order = Order(
            order_id="TEST123",
            user_email="test@example.com",
            items=[self.cart_item],
            shipping_info={"address": "123 Test St"},
            payment_info={"method": "credit_card"},
            total_amount=21.98
        )
    
    def test_send_order_confirmation(self):
        """Test sending order confirmation email"""
        # Capture console output
        captured_output = StringIO()
        sys.stdout = captured_output
        
        result = EmailService.send_order_confirmation("test@example.com", self.order)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        self.assertTrue(result)
        output = captured_output.getvalue()
        self.assertIn("EMAIL SENT", output)
        self.assertIn("test@example.com", output)
        self.assertIn("TEST123", output)


if __name__ == '__main__':
    unittest.main()

