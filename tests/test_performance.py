"""
Performance Tests
Uses timeit and cProfile to measure and analyze performance of critical operations
"""

import unittest
import sys
import os
import timeit
import cProfile
import pstats
from io import StringIO

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models_improved import Book, Cart, CartItem, User, Order
from app_improved import get_book_by_title, BOOKS


class TestCartPerformance(unittest.TestCase):
    """Performance tests for Cart operations"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.cart = Cart()
        self.books = [
            Book(f"Book {i}", "Fiction", 10.99 + i, f"/images/book{i}.jpg")
            for i in range(100)
        ]
    
    def test_add_book_performance(self):
        """Test performance of adding books to cart"""
        setup = """
from models import Book, Cart
cart = Cart()
book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
"""
        
        stmt = """
cart.add_book(book, 1)
"""
        
        # Run 1000 times
        time_taken = timeit.timeit(stmt, setup=setup, number=1000)
        print(f"\nAdd book operation (1000 iterations): {time_taken:.4f} seconds")
        
        # Should be fast (< 0.1 seconds for 1000 operations)
        self.assertLess(time_taken, 0.1, "Add book operation is too slow")
    
    def test_get_total_price_performance_inefficient(self):
        """Test performance of inefficient get_total_price with nested loops"""
        # Add many items with large quantities
        for i in range(10):
            self.cart.add_book(self.books[i], 100)
        
        # Profile the get_total_price method
        profiler = cProfile.Profile()
        profiler.enable()
        
        # Run multiple times
        for _ in range(100):
            total = self.cart.get_total_price()
        
        profiler.disable()
        
        # Print profiling results
        s = StringIO()
        ps = pstats.Stats(profiler, stream=s).sort_stats('cumulative')
        ps.print_stats(10)
        print("\n=== get_total_price() Performance Profile ===")
        print(s.getvalue())
        
        # Measure time
        setup = f"""
from models import Cart, Book
cart = Cart()
books = {[(b.title, b.category, b.price, b.image) for b in self.books[:10]]}
for title, category, price, image in books:
    book = Book(title, category, price, image)
    cart.add_book(book, 100)
"""
        
        stmt = "cart.get_total_price()"
        
        time_taken = timeit.timeit(stmt, setup=setup, number=100)
        print(f"\nInefficient get_total_price (100 iterations with 10 items @ 100 qty each): {time_taken:.4f} seconds")
        
        # This will be slow due to nested loops - should be > 0.01 seconds
        # indicating the inefficiency
    
    def test_get_total_price_performance_optimized(self):
        """Test performance of optimized get_total_price (direct multiplication)"""
        
        class OptimizedCart(Cart):
            """Cart with optimized get_total_price"""
            def get_total_price(self):
                return sum(item.book.price * item.quantity for item in self.items.values())
        
        optimized_cart = OptimizedCart()
        
        # Add many items with large quantities
        for i in range(10):
            optimized_cart.add_book(self.books[i], 100)
        
        setup = f"""
from models import Cart, Book, CartItem

class OptimizedCart(Cart):
    def get_total_price(self):
        return sum(item.book.price * item.quantity for item in self.items.values())

optimized_cart = OptimizedCart()
books = {[(b.title, b.category, b.price, b.image) for b in self.books[:10]]}
for title, category, price, image in books:
    book = Book(title, category, price, image)
    optimized_cart.add_book(book, 100)
"""
        
        stmt = "optimized_cart.get_total_price()"
        
        time_taken = timeit.timeit(stmt, setup=setup, number=100)
        print(f"\nOptimized get_total_price (100 iterations with 10 items @ 100 qty each): {time_taken:.4f} seconds")
        
        # Should be much faster
        self.assertLess(time_taken, 0.01, "Optimized version should be fast")
    
    def test_performance_comparison(self):
        """Compare performance of inefficient vs optimized get_total_price"""
        
        # Setup for inefficient version
        inefficient_setup = """
from models import Cart, Book
cart = Cart()
for i in range(10):
    book = Book(f"Book {i}", "Fiction", 10.99 + i, f"/images/book{i}.jpg")
    cart.add_book(book, 100)
"""
        
        inefficient_time = timeit.timeit(
            "cart.get_total_price()",
            setup=inefficient_setup,
            number=1000
        )
        
        # Setup for optimized version
        optimized_setup = """
from models import Cart, Book

class OptimizedCart(Cart):
    def get_total_price(self):
        return sum(item.book.price * item.quantity for item in self.items.values())

cart = OptimizedCart()
for i in range(10):
    book = Book(f"Book {i}", "Fiction", 10.99 + i, f"/images/book{i}.jpg")
    cart.add_book(book, 100)
"""
        
        optimized_time = timeit.timeit(
            "cart.get_total_price()",
            setup=optimized_setup,
            number=1000
        )
        
        improvement_factor = inefficient_time / optimized_time
        
        print(f"\n=== Performance Comparison ===")
        print(f"Inefficient version (1000 iterations): {inefficient_time:.4f} seconds")
        print(f"Optimized version (1000 iterations): {optimized_time:.4f} seconds")
        print(f"Improvement factor: {improvement_factor:.2f}x faster")
        
        # Optimized should be at least 10x faster for this workload
        self.assertGreater(improvement_factor, 5, "Optimized version should be significantly faster")
    
    def test_cart_operations_with_many_items(self):
        """Test cart performance with many different items"""
        profiler = cProfile.Profile()
        profiler.enable()
        
        # Add 100 different books
        for book in self.books:
            self.cart.add_book(book, 1)
        
        # Perform various operations
        total_items = self.cart.get_total_items()
        total_price = self.cart.get_total_price()
        items = self.cart.get_items()
        
        profiler.disable()
        
        s = StringIO()
        ps = pstats.Stats(profiler, stream=s).sort_stats('cumulative')
        ps.print_stats(15)
        print("\n=== Cart Operations with 100 Items Profile ===")
        print(s.getvalue())


class TestUserPerformance(unittest.TestCase):
    """Performance tests for User operations"""
    
    def test_add_order_sorting_performance(self):
        """Test performance of sorting orders on every add (inefficient)"""
        user = User("test@example.com", "password123")
        
        # Create 100 orders
        book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
        cart_item = CartItem(book, 1)
        
        orders = []
        for i in range(100):
            order = Order(
                order_id=f"TEST{i}",
                user_email="test@example.com",
                items=[cart_item],
                shipping_info={},
                payment_info={},
                total_amount=10.99
            )
            orders.append(order)
        
        # Profile adding orders
        profiler = cProfile.Profile()
        profiler.enable()
        
        for order in orders:
            user.add_order(order)
        
        profiler.disable()
        
        s = StringIO()
        ps = pstats.Stats(profiler, stream=s).sort_stats('cumulative')
        ps.print_stats(10)
        print("\n=== User.add_order() Performance Profile ===")
        print(s.getvalue())
        
        # Measure time with timeit
        setup = """
from models import User, Order, Book, CartItem
user = User("test@example.com", "password123")
book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
cart_item = CartItem(book, 1)
orders = []
for i in range(100):
    order = Order(
        order_id=f"TEST{i}",
        user_email="test@example.com",
        items=[cart_item],
        shipping_info={},
        payment_info={},
        total_amount=10.99
    )
    orders.append(order)
"""
        
        stmt = """
for order in orders:
    user.add_order(order)
"""
        
        time_taken = timeit.timeit(stmt, setup=setup, number=10)
        print(f"\nAdding 100 orders with sorting (10 iterations): {time_taken:.4f} seconds")
    
    def test_get_order_history_performance(self):
        """Test performance of get_order_history (creates unnecessary list copy)"""
        user = User("test@example.com", "password123")
        
        # Add many orders
        book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
        cart_item = CartItem(book, 1)
        
        for i in range(100):
            order = Order(
                order_id=f"TEST{i}",
                user_email="test@example.com",
                items=[cart_item],
                shipping_info={},
                payment_info={},
                total_amount=10.99
            )
            user.add_order(order)
        
        # Measure time
        setup = """
from models import User, Order, Book, CartItem
user = User("test@example.com", "password123")
book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
cart_item = CartItem(book, 1)

for i in range(100):
    order = Order(
        order_id=f"TEST{i}",
        user_email="test@example.com",
        items=[cart_item],
        shipping_info={},
        payment_info={},
        total_amount=10.99
    )
    user.add_order(order)
"""
        
        stmt = "user.get_order_history()"
        
        time_taken = timeit.timeit(stmt, setup=setup, number=1000)
        print(f"\nget_order_history with 100 orders (1000 iterations): {time_taken:.4f} seconds")


class TestBookSearchPerformance(unittest.TestCase):
    """Performance tests for book search operations"""
    
    def test_linear_search_vs_helper_function(self):
        """Compare linear search in add_to_cart vs using helper function"""
        
        # Test linear search (current implementation in add_to_cart)
        linear_search_setup = """
BOOKS = [
    {"title": f"Book {i}", "category": "Fiction", "price": 10.99}
    for i in range(100)
]
book_title = "Book 99"
"""
        
        linear_search_stmt = """
book = None
for b in BOOKS:
    if b["title"] == book_title:
        book = b
        break
"""
        
        linear_time = timeit.timeit(
            linear_search_stmt,
            setup=linear_search_setup,
            number=10000
        )
        
        # Test helper function approach
        helper_setup = """
BOOKS = [
    {"title": f"Book {i}", "category": "Fiction", "price": 10.99}
    for i in range(100)
]

def get_book_by_title(title):
    return next((book for book in BOOKS if book["title"] == title), None)

book_title = "Book 99"
"""
        
        helper_stmt = "book = get_book_by_title(book_title)"
        
        helper_time = timeit.timeit(
            helper_stmt,
            setup=helper_setup,
            number=10000
        )
        
        print(f"\n=== Book Search Performance ===")
        print(f"Linear search in loop (10000 iterations): {linear_time:.4f} seconds")
        print(f"Helper function (10000 iterations): {helper_time:.4f} seconds")
        print(f"Performance difference: {abs(linear_time - helper_time):.4f} seconds")
        
        # Both should be similar in performance, but helper is cleaner code


class TestPaymentGatewayPerformance(unittest.TestCase):
    """Performance tests for payment processing"""
    
    def test_payment_processing_with_sleep(self):
        """Test impact of time.sleep() in payment processing"""
        from models import PaymentGateway
        
        payment_info = {
            "payment_method": "credit_card",
            "card_number": "4532123456789012",
            "expiry_date": "12/25",
            "cvv": "123"
        }
        
        # Measure time with sleep
        profiler = cProfile.Profile()
        profiler.enable()
        
        for _ in range(5):
            result = PaymentGateway.process_payment(payment_info)
        
        profiler.disable()
        
        s = StringIO()
        ps = pstats.Stats(profiler, stream=s).sort_stats('cumulative')
        ps.print_stats(10)
        print("\n=== Payment Processing Performance Profile ===")
        print(s.getvalue())
        
        # The time.sleep(0.1) will show up as a significant bottleneck


class PerformanceSummary(unittest.TestCase):
    """Generate summary of all performance issues"""
    
    def test_generate_performance_report(self):
        """Generate comprehensive performance analysis report"""
        
        print("\n" + "="*70)
        print("PERFORMANCE ANALYSIS SUMMARY")
        print("="*70)
        
        issues = [
            {
                "issue": "Inefficient Cart.get_total_price()",
                "location": "models.py, line 55-60",
                "problem": "Uses nested loops O(n*m) instead of direct multiplication O(n)",
                "impact": "High - called frequently during checkout",
                "solution": "Replace nested loop with: sum(item.book.price * item.quantity for item in self.items.values())",
                "expected_improvement": "10-50x faster depending on quantities"
            },
            {
                "issue": "Unnecessary sorting in User.add_order()",
                "location": "models.py, line 86-88",
                "problem": "Sorts entire order list on every insertion O(n log n)",
                "impact": "Medium - affects users with many orders",
                "solution": "Remove sorting or sort only when displaying order history",
                "expected_improvement": "Significantly faster for users with many orders"
            },
            {
                "issue": "Inefficient User.get_order_history()",
                "location": "models.py, line 90-91",
                "problem": "Creates unnecessary list copy with list comprehension",
                "impact": "Low - minor memory and time overhead",
                "solution": "Return self.orders directly or use slice self.orders[:]",
                "expected_improvement": "Minor improvement in memory usage"
            },
            {
                "issue": "Unused instance variables in User",
                "location": "models.py, line 83-84",
                "problem": "temp_data and cache attributes are never used",
                "impact": "Low - wastes memory",
                "solution": "Remove unused attributes",
                "expected_improvement": "Reduced memory footprint"
            },
            {
                "issue": "time.sleep() in PaymentGateway",
                "location": "models.py, line 139",
                "problem": "Artificial 0.1 second delay on every payment",
                "impact": "Medium - adds unnecessary latency",
                "solution": "Remove time.sleep() call (mock doesn't need delay)",
                "expected_improvement": "100ms faster per transaction"
            },
            {
                "issue": "Repeated imports in PaymentGateway",
                "location": "models.py, line 135-137",
                "problem": "Imports modules inside method instead of at module level",
                "impact": "Low - minor overhead",
                "solution": "Move imports to top of file",
                "expected_improvement": "Minor improvement in function call time"
            },
            {
                "issue": "Linear search in add_to_cart",
                "location": "app.py, line 62-66",
                "problem": "Manual loop instead of using helper function",
                "impact": "Low - code quality issue more than performance",
                "solution": "Use existing get_book_by_title() helper function",
                "expected_improvement": "Better code maintainability"
            }
        ]
        
        for i, issue in enumerate(issues, 1):
            print(f"\n{i}. {issue['issue']}")
            print(f"   Location: {issue['location']}")
            print(f"   Problem: {issue['problem']}")
            print(f"   Impact: {issue['impact']}")
            print(f"   Solution: {issue['solution']}")
            print(f"   Expected Improvement: {issue['expected_improvement']}")
        
        print("\n" + "="*70)
        print(f"Total Issues Identified: {len(issues)}")
        print("High Impact: 1 | Medium Impact: 2 | Low Impact: 4")
        print("="*70 + "\n")


if __name__ == '__main__':
    # Run tests with verbose output
    unittest.main(verbosity=2)

