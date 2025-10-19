# Test Case Documentation
## Online Bookstore Flask Application

**Author:** Test Engineering Team  
**Date:** October 13, 2025  
**Version:** 1.0  
**Total Test Cases:** 83

---

## Table of Contents

1. [Overview](#overview)
2. [Test Suite Structure](#test-suite-structure)
3. [Unit Tests (35 test cases)](#unit-tests)
4. [Integration Tests (38 test cases)](#integration-tests)
5. [Performance Tests (10 test cases)](#performance-tests)
6. [Test Execution Guide](#test-execution-guide)
7. [Test Data and Fixtures](#test-data-and-fixtures)
8. [Expected Results and Coverage](#expected-results-and-coverage)

---

## Overview

### Test Suite Summary

| Test Type | File | Test Cases | Coverage | Purpose |
|-----------|------|------------|----------|---------|
| **Unit Tests** | `test_models.py` | 35 | 95%+ | Test individual model classes |
| **Integration Tests** | `test_app.py` | 38 | 90%+ | Test Flask routes and workflows |
| **Performance Tests** | `test_performance.py` | 10 | 100% | Test performance and profiling |
| **Total** | 3 files | **83** | **88%+** | Complete application testing |

### Test Categories

```
📋 Test Categories
├── Unit Tests (35)
│   ├── Book Model (3)
│   ├── CartItem Model (4)
│   ├── Cart Model (16)
│   ├── User Model (5)
│   ├── Order Model (2)
│   ├── PaymentGateway (4)
│   └── EmailService (1)
│
├── Integration Tests (38)
│   ├── Index Route (3)
│   ├── Cart Routes (12)
│   ├── Checkout Routes (8)
│   ├── Authentication (11)
│   ├── Order Confirmation (2)
│   └── End-to-End (2)
│
└── Performance Tests (10)
    ├── Cart Performance (5)
    ├── User Performance (2)
    ├── Search Performance (1)
    ├── Payment Performance (1)
    └── Summary Report (1)
```

---

## Unit Tests

### File: `tests/test_models.py`

Unit tests focus on testing individual model classes in isolation to ensure each component functions correctly.

---

### TestBook Class (3 test cases)

Tests the Book model class initialization and edge cases.

#### TC-001: test_book_initialization
**Purpose:** Verify Book object creation with valid data  
**Test Data:**
- Title: "Test Book"
- Category: "Fiction"
- Price: 10.99
- Image: "/images/test.jpg"

**Steps:**
1. Create Book instance with valid parameters
2. Verify all attributes are set correctly

**Expected Result:** Book object created with correct attribute values  
**Assertions:**
- `self.assertEqual(book.title, "Test Book")`
- `self.assertEqual(book.category, "Fiction")`
- `self.assertEqual(book.price, 10.99)`
- `self.assertEqual(book.image, "/images/test.jpg")`

#### TC-002: test_book_with_zero_price
**Purpose:** Test edge case with zero price  
**Test Data:** Price: 0.0  
**Expected Result:** Book accepts zero price  
**Business Rule:** Free books should be allowed

#### TC-003: test_book_with_negative_price
**Purpose:** Test edge case with negative price  
**Test Data:** Price: -5.99  
**Expected Result:** Book accepts negative price  
**Note:** Edge case testing - business logic may need to validate this

---

### TestCartItem Class (4 test cases)

Tests the CartItem model class functionality.

#### TC-004: test_cart_item_initialization
**Purpose:** Verify CartItem creation with book and quantity  
**Test Data:**
- Book: Test book object
- Quantity: 2

**Steps:**
1. Create Book instance
2. Create CartItem with book and quantity
3. Verify attributes

**Expected Result:** CartItem created with correct book and quantity

#### TC-005: test_cart_item_default_quantity
**Purpose:** Test default quantity behavior  
**Test Data:** Book without explicit quantity  
**Expected Result:** Default quantity should be 1

#### TC-006: test_cart_item_get_total_price
**Purpose:** Test total price calculation  
**Test Data:**
- Book price: 10.99
- Quantity: 3

**Steps:**
1. Create CartItem with quantity 3
2. Call get_total_price()
3. Verify calculation

**Expected Result:** Total = 10.99 × 3 = 32.97  
**Formula:** `price × quantity`

#### TC-007: test_cart_item_zero_quantity
**Purpose:** Test behavior with zero quantity  
**Test Data:** Quantity: 0  
**Expected Result:** Total price should be 0.0

---

### TestCart Class (16 test cases)

Tests the shopping cart functionality - the most critical component.

#### TC-008: test_cart_initialization
**Purpose:** Verify empty cart creation  
**Expected Result:**
- `cart.is_empty()` returns `True`
- `len(cart.items)` equals 0

#### TC-009: test_add_single_book
**Purpose:** Test adding one book to empty cart  
**Test Data:**
- Book: "Book 1"
- Quantity: 1

**Steps:**
1. Create empty cart
2. Add single book
3. Verify cart state

**Expected Result:**
- `cart.is_empty()` returns `False`
- `cart.get_total_items()` equals 1
- Book title in `cart.items`

#### TC-010: test_add_multiple_books
**Purpose:** Test adding different books  
**Test Data:**
- Book 1: Quantity 2
- Book 2: Quantity 1

**Expected Result:**
- Total items: 3
- Number of unique items: 2

#### TC-011: test_add_same_book_twice
**Purpose:** Test quantity accumulation for same book  
**Test Data:**
- First add: Quantity 2
- Second add: Quantity 3

**Steps:**
1. Add same book twice with different quantities
2. Verify quantity accumulation

**Expected Result:**
- Final quantity: 5 (2 + 3)
- Total items: 5
- Only one entry in cart

#### TC-012: test_remove_book
**Purpose:** Test book removal from cart  
**Test Data:** Cart with 2 different books  

**Steps:**
1. Add two books to cart
2. Remove one book
3. Verify removal

**Expected Result:**
- Book removed from cart
- Other book remains
- Total items updated

#### TC-013: test_remove_nonexistent_book
**Purpose:** Test removing book that doesn't exist  
**Expected Result:** No error should occur, cart unchanged

#### TC-014: test_update_quantity
**Purpose:** Test updating book quantity  
**Test Data:**
- Initial quantity: 2
- New quantity: 5

**Expected Result:** Quantity updated to 5

#### TC-015: test_update_quantity_to_zero (Bug Test)
**Purpose:** Test updating quantity to zero  
**Test Data:** New quantity: 0  
**Expected Behavior:** Item should be removed  
**Actual Behavior (Bug):** Item remains with quantity 0  
**Status:** 🐛 Identifies intentional bug

#### TC-016: test_update_quantity_negative (Edge Case)
**Purpose:** Test negative quantity  
**Test Data:** New quantity: -1  
**Expected Result:** Quantity set to -1 (edge case)  
**Note:** Business logic should validate this

#### TC-017: test_get_total_price_empty_cart
**Purpose:** Test total price of empty cart  
**Expected Result:** Price equals 0.0

#### TC-018: test_get_total_price_single_book
**Purpose:** Test total price calculation with one book  
**Test Data:**
- Book price: 10.99
- Quantity: 2

**Expected Result:** Total = 21.98

#### TC-019: test_get_total_price_multiple_books
**Purpose:** Test total price with multiple books  
**Test Data:**
- Book 1: $10.99 × 2 = $21.98
- Book 2: $15.99 × 1 = $15.99

**Expected Result:** Total = $37.97  
**Precision:** 2 decimal places

#### TC-020: test_clear_cart
**Purpose:** Test clearing all items  
**Steps:**
1. Add multiple books
2. Clear cart
3. Verify empty state

**Expected Result:** Cart becomes empty

#### TC-021: test_get_items
**Purpose:** Test retrieving cart items as list  
**Expected Result:**
- Returns list of CartItem objects
- List length matches item count

#### TC-022: test_is_empty_true
**Purpose:** Test empty cart detection  
**Expected Result:** `is_empty()` returns `True` for empty cart

#### TC-023: test_is_empty_false
**Purpose:** Test non-empty cart detection  
**Expected Result:** `is_empty()` returns `False` after adding items

---

### TestUser Class (5 test cases)

Tests user account functionality.

#### TC-024: test_user_initialization
**Purpose:** Test user creation with all fields  
**Test Data:**
- Email: "test@example.com"
- Password: "password123"
- Name: "Test User"
- Address: "123 Test St"

**Expected Result:** All attributes set correctly, empty orders list

#### TC-025: test_user_initialization_minimal
**Purpose:** Test user creation with minimal fields  
**Test Data:** Only email and password  
**Expected Result:** Name and address default to empty strings

#### TC-026: test_add_order
**Purpose:** Test adding order to user  
**Steps:**
1. Create user
2. Create mock order
3. Add order to user
4. Verify order in user's history

**Expected Result:** Order appears in user's orders list

#### TC-027: test_add_multiple_orders
**Purpose:** Test adding multiple orders  
**Test Data:** 3 different orders  
**Expected Result:** All 3 orders in user's history

#### TC-028: test_get_order_history
**Purpose:** Test retrieving order history  
**Expected Result:** Returns list of user's orders

---

### TestOrder Class (2 test cases)

Tests order management functionality.

#### TC-029: test_order_initialization
**Purpose:** Test order creation with complete data  
**Test Data:**
- Order ID: "TEST123"
- User email: "test@example.com"
- Items: Cart items list
- Shipping info: Complete address
- Payment info: Payment method and transaction ID
- Total amount: 21.98

**Expected Result:**
- All attributes set correctly
- Status: "Confirmed"
- Order date: Current datetime

#### TC-030: test_order_to_dict
**Purpose:** Test order serialization to dictionary  
**Expected Result:**
- Dictionary contains all order fields
- Proper data types
- Date formatted as string

---

### TestPaymentGateway Class (4 test cases)

Tests payment processing functionality.

#### TC-031: test_successful_payment
**Purpose:** Test successful payment processing  
**Test Data:**
- Payment method: "credit_card"
- Card number: "4532123456789012"
- Expiry: "12/25"
- CVV: "123"

**Expected Result:**
- `success`: `True`
- `message`: "Payment processed successfully"
- `transaction_id`: Starts with "TXN"

#### TC-032: test_failed_payment_card_ending_1111
**Purpose:** Test payment failure scenario  
**Test Data:** Card number ending in "1111"  
**Expected Result:**
- `success`: `False`
- `message`: Contains "Payment failed"
- `transaction_id`: `None`

#### TC-033: test_paypal_payment (Bug Test)
**Purpose:** Test PayPal payment processing  
**Test Data:**
- Payment method: "paypal"
- Empty card fields

**Expected Result:** Should validate PayPal email  
**Actual Behavior (Bug):** Passes without validation  
**Status:** 🐛 Identifies missing PayPal validation

#### TC-034: test_empty_card_number (Bug Test)
**Purpose:** Test empty card number validation  
**Test Data:** Empty card number  
**Expected Result:** Should fail validation  
**Actual Behavior (Bug):** Succeeds  
**Status:** 🐛 Identifies missing validation

---

### TestEmailService Class (1 test case)

Tests email confirmation functionality.

#### TC-035: test_send_order_confirmation
**Purpose:** Test email sending functionality  
**Test Method:** Capture console output  
**Steps:**
1. Redirect stdout to capture output
2. Call send_order_confirmation
3. Restore stdout
4. Verify output content

**Expected Result:**
- Function returns `True`
- Console output contains email details
- Order ID appears in output

---

## Integration Tests

### File: `tests/test_app.py`

Integration tests verify that different components work together correctly, testing complete user workflows through the Flask application.

---

### TestIndexRoute Class (3 test cases)

Tests the home page functionality.

#### TC-036: test_index_page_loads
**Purpose:** Verify homepage loads successfully  
**Method:** GET request to '/'  
**Expected Result:**
- Status code: 200
- Response contains "Bookstore"

#### TC-037: test_index_displays_books
**Purpose:** Test book display on homepage  
**Steps:**
1. Send GET request to homepage
2. Check response for book titles

**Expected Result:**
- All book titles appear in response
- Page loads successfully

#### TC-038: test_index_logged_out
**Purpose:** Test homepage when user is not logged in  
**Expected Result:**
- Page loads successfully
- "Login" text appears in response

---

### TestCartRoutes Class (12 test cases)

Tests all cart-related functionality through web interface.

#### TC-039: test_add_to_cart_valid_book
**Purpose:** Test adding valid book via POST request  
**Method:** POST to '/add-to-cart'  
**Form Data:**
- title: 'The Great Gatsby'
- quantity: '2'

**Expected Result:**
- Status code: 200
- Cart total items: 2

#### TC-040: test_add_to_cart_invalid_book
**Purpose:** Test adding non-existent book  
**Form Data:**
- title: 'Nonexistent Book'
- quantity: '1'

**Expected Result:**
- Status code: 200
- Cart remains empty

#### TC-041: test_add_to_cart_no_quantity
**Purpose:** Test default quantity behavior  
**Form Data:** Only title (no quantity)  
**Expected Result:** Default quantity of 1 used

#### TC-042: test_add_to_cart_invalid_quantity (Bug Test)
**Purpose:** Test invalid quantity input  
**Form Data:** quantity: 'invalid'  
**Expected Result:** Should handle gracefully  
**Actual Behavior (Bug):** Raises ValueError  
**Status:** 🐛 Identifies missing input validation

#### TC-043: test_view_cart_empty
**Purpose:** Test viewing empty cart  
**Method:** GET to '/cart'  
**Expected Result:**
- Status code: 200
- Response contains "empty" (case-insensitive)

#### TC-044: test_view_cart_with_items
**Purpose:** Test viewing cart with items  
**Steps:**
1. Add item to cart
2. View cart page

**Expected Result:**
- Status code: 200
- Book title appears in response

#### TC-045: test_remove_from_cart
**Purpose:** Test item removal via POST  
**Steps:**
1. Add item to cart
2. Remove item via POST request
3. Verify removal

**Expected Result:** Cart becomes empty

#### TC-046: test_update_cart_quantity
**Purpose:** Test quantity update  
**Steps:**
1. Add item with quantity 2
2. Update to quantity 5
3. Verify update

**Expected Result:** Total items: 5

#### TC-047: test_update_cart_quantity_to_zero (Bug Test)
**Purpose:** Test updating quantity to zero  
**Expected Behavior:** Item should be removed  
**Actual Behavior (Bug):** Item remains  
**Status:** 🐛 Identifies cart bug

#### TC-048: test_clear_cart
**Purpose:** Test clearing entire cart  
**Steps:**
1. Add multiple items
2. Clear cart via POST
3. Verify empty state

**Expected Result:** Cart becomes empty

#### TC-049: test_cart_operations_sequence
**Purpose:** Test sequence of cart operations  
**Steps:**
1. Add items
2. Update quantities
3. Remove items
4. Clear cart

**Expected Result:** All operations work correctly

#### TC-050: test_cart_persistence_across_requests
**Purpose:** Test cart state persistence  
**Steps:**
1. Add items in one request
2. View cart in another request
3. Verify items persist

**Expected Result:** Cart maintains state between requests

---

### TestCheckoutRoutes Class (8 test cases)

Tests the complete checkout process.

#### TC-051: test_checkout_with_empty_cart
**Purpose:** Test checkout prevention with empty cart  
**Method:** GET to '/checkout'  
**Expected Result:**
- Redirected (follow_redirects=True)
- Response contains "empty"

#### TC-052: test_checkout_with_items
**Purpose:** Test checkout page with cart items  
**Steps:**
1. Add items to cart
2. Access checkout page

**Expected Result:**
- Status code: 200
- Response contains "Checkout"

#### TC-053: test_process_checkout_valid_data
**Purpose:** Test successful checkout completion  
**Form Data:**
- Complete shipping information
- Valid payment details

**Steps:**
1. Add item to cart
2. Submit complete checkout form
3. Verify success

**Expected Result:**
- Status code: 200
- Cart cleared after checkout

#### TC-054: test_process_checkout_missing_fields
**Purpose:** Test checkout with incomplete data  
**Form Data:** Only name and email (missing address, city, zip)  
**Expected Result:**
- Status code: 200
- Cart still has items (checkout failed)

#### TC-055: test_process_checkout_with_discount_code
**Purpose:** Test valid discount code application  
**Form Data:** discount_code: 'SAVE10'  
**Expected Result:**
- Status code: 200
- Response contains "Discount applied"

#### TC-056: test_process_checkout_invalid_discount_code
**Purpose:** Test invalid discount code handling  
**Form Data:** discount_code: 'INVALID'  
**Expected Result:** Response contains "Invalid discount code"

#### TC-057: test_process_checkout_case_insensitive_discount (Bug Test)
**Purpose:** Test discount code case sensitivity  
**Form Data:** discount_code: 'save10' (lowercase)  
**Expected Behavior:** Should work (case-insensitive)  
**Actual Behavior (Bug):** Shows "Invalid discount code"  
**Status:** 🐛 Identifies case-sensitivity bug

#### TC-058: test_process_checkout_failed_payment
**Purpose:** Test payment failure handling  
**Form Data:** Card number ending in '1111'  
**Expected Result:**
- Response contains "Payment failed"
- Cart still has items

---

### TestUserAuthentication Class (11 test cases)

Tests user registration, login, and account management.

#### TC-059: test_register_new_user
**Purpose:** Test user registration with valid data  
**Method:** POST to '/register'  
**Form Data:**
- email: 'newuser@example.com'
- password: 'password123'
- name: 'New User'
- address: '456 New St'

**Expected Result:**
- Status code: 200
- User added to users dictionary

#### TC-060: test_register_missing_fields
**Purpose:** Test registration with missing required fields  
**Form Data:** Only email (missing password and name)  
**Expected Result:**
- Status code: 200
- User NOT added to users dictionary

#### TC-061: test_register_duplicate_email
**Purpose:** Test registration with existing email  
**Form Data:** Email that already exists  
**Expected Result:** Response contains "already exists"

#### TC-062: test_register_case_insensitive_email (Bug Test)
**Purpose:** Test email case sensitivity in registration  
**Form Data:** Same email in different case  
**Expected Behavior:** Should detect duplicate  
**Actual Behavior (Bug):** Creates duplicate account  
**Status:** 🐛 Identifies case-sensitivity bug

#### TC-063: test_login_valid_credentials
**Purpose:** Test successful login  
**Steps:**
1. Clear session
2. Submit valid login credentials
3. Verify success

**Expected Result:** Response contains "Logged in successfully"

#### TC-064: test_login_invalid_email
**Purpose:** Test login with non-existent email  
**Expected Result:** Response contains "Invalid"

#### TC-065: test_login_invalid_password
**Purpose:** Test login with wrong password  
**Expected Result:** Response contains "Invalid"

#### TC-066: test_logout
**Purpose:** Test user logout  
**Steps:**
1. Set session to logged-in state
2. Access logout route
3. Verify logout

**Expected Result:** Response contains "Logged out"

#### TC-067: test_account_page_requires_login
**Purpose:** Test protected route access  
**Method:** GET to '/account' without login  
**Expected Result:** Response contains "log in"

#### TC-068: test_account_page_logged_in
**Purpose:** Test account page access when logged in  
**Steps:**
1. Set session to logged-in state
2. Access account page

**Expected Result:**
- Status code: 200
- Response contains "Account"

#### TC-069: test_update_profile
**Purpose:** Test profile update functionality  
**Steps:**
1. Login user
2. Submit profile update form
3. Verify changes

**Expected Result:** User attributes updated

---

### TestOrderConfirmation Class (2 test cases)

Tests order confirmation functionality.

#### TC-070: test_order_confirmation_valid_order
**Purpose:** Test viewing order confirmation with valid order  
**Steps:**
1. Create test order
2. Store in orders dictionary
3. Access confirmation page
4. Clean up

**Expected Result:**
- Status code: 200
- Order ID appears in response

#### TC-071: test_order_confirmation_invalid_order
**Purpose:** Test handling of invalid order ID  
**Method:** GET to '/order-confirmation/INVALID'  
**Expected Result:** Response contains "not found"

---

### TestEndToEndWorkflow Class (2 test cases)

Tests complete user workflows from start to finish.

#### TC-072: test_complete_shopping_workflow
**Purpose:** Test entire shopping process  
**Steps:**
1. Browse homepage
2. Add item to cart
3. View cart
4. Go to checkout
5. Complete checkout
6. Verify cart cleared

**Expected Result:** Complete workflow succeeds, cart emptied

#### TC-073: test_user_registration_to_order
**Purpose:** Test complete user journey  
**Steps:**
1. Register new user
2. Add item to cart (auto-logged in)
3. Complete checkout
4. Verify order in user history
5. Clean up

**Expected Result:**
- User created and logged in
- Order completed
- Order appears in user's history

---

## Performance Tests

### File: `tests/test_performance.py`

Performance tests use `timeit` and `cProfile` to measure and analyze the performance of critical operations.

---

### TestCartPerformance Class (5 test cases)

Tests cart operation performance and identifies bottlenecks.

#### TC-074: test_add_book_performance
**Purpose:** Benchmark book addition operation  
**Method:** `timeit.timeit()` with 1000 iterations  
**Test Setup:**
```python
cart = Cart()
book = Book("Test Book", "Fiction", 10.99, "/images/test.jpg")
```
**Statement:** `cart.add_book(book, 1)`  
**Expected Result:** < 0.1 seconds for 1000 operations  
**Performance Threshold:** Fast operation (microseconds per call)

#### TC-075: test_get_total_price_performance_inefficient
**Purpose:** Profile inefficient `get_total_price()` method  
**Method:** `cProfile.Profile()` and `timeit`  
**Test Data:** 10 items with 100 quantity each  
**Inefficient Code:**
```python
def get_total_price(self):
    total = 0
    for item in self.items.values():
        for i in range(item.quantity):  # Nested loop!
            total += item.book.price
    return total
```
**Expected Result:**
- Shows nested loop overhead in profile
- Slow performance (>0.01 seconds)
- O(n×m) complexity visible

#### TC-076: test_get_total_price_performance_optimized
**Purpose:** Benchmark optimized `get_total_price()`  
**Optimized Code:**
```python
def get_total_price(self):
    return sum(item.book.price * item.quantity for item in self.items.values())
```
**Expected Result:**
- Much faster than inefficient version
- < 0.01 seconds for same workload
- O(n) complexity

#### TC-077: test_performance_comparison
**Purpose:** Compare inefficient vs optimized implementations  
**Method:** Run both versions with identical workload  
**Metrics Measured:**
- Execution time for both versions
- Performance improvement factor
- Complexity difference

**Expected Results:**
- Optimized version ≥5x faster
- Clear improvement demonstration
- Quantified performance gain

#### TC-078: test_cart_operations_with_many_items
**Purpose:** Profile cart with large dataset  
**Method:** `cProfile` with 100 different books  
**Operations Profiled:**
- Adding 100 books
- Getting total items
- Getting total price
- Getting items list

**Expected Result:** Profile shows performance bottlenecks

---

### TestUserPerformance Class (2 test cases)

Tests user-related operation performance.

#### TC-079: test_add_order_sorting_performance
**Purpose:** Analyze sorting overhead in `add_order()`  
**Method:** Profile and time measurement  
**Test Data:** 100 orders added sequentially  
**Inefficient Code:**
```python
def add_order(self, order):
    self.orders.append(order)
    self.orders.sort(key=lambda x: x.order_date)  # Sort every time!
```
**Expected Result:**
- Profile shows sorting overhead
- O(n² log n) complexity for n orders
- Significant time with many orders

#### TC-080: test_get_order_history_performance
**Purpose:** Measure order history retrieval performance  
**Method:** `timeit` with 1000 calls  
**Test Data:** User with 100 orders  
**Inefficient Code:**
```python
def get_order_history(self):
    return [order for order in self.orders]  # Unnecessary list copy
```
**Expected Result:** Minor overhead from list comprehension

---

### TestBookSearchPerformance Class (1 test case)

Tests book search operation performance.

#### TC-081: test_linear_search_vs_helper_function
**Purpose:** Compare search implementations  
**Method:** `timeit` comparison  
**Test Data:** 100 books, search for book at end  

**Linear Search:**
```python
book = None
for b in BOOKS:
    if b["title"] == book_title:
        book = b
        break
```

**Helper Function:**
```python
def get_book_by_title(title):
    return next((book for book in BOOKS if book["title"] == title), None)
```

**Expected Result:** Similar performance, helper is cleaner code

---

### TestPaymentGatewayPerformance Class (1 test case)

Tests payment processing performance.

#### TC-082: test_payment_processing_with_sleep
**Purpose:** Identify artificial delay in payment processing  
**Method:** `cProfile` analysis  
**Test Data:** 5 payment transactions  
**Code with Issue:**
```python
def process_payment(payment_info):
    # ... processing logic ...
    time.sleep(0.1)  # Artificial 100ms delay!
    # ... more logic ...
```
**Expected Result:**
- Profile shows `time.sleep()` as major bottleneck
- 100ms × 5 = 500ms wasted time
- Clear identification of unnecessary delay

---

### PerformanceSummary Class (1 test case)

Generates comprehensive performance analysis report.

#### TC-083: test_generate_performance_report
**Purpose:** Generate comprehensive performance analysis  
**Method:** Consolidate all performance findings  
**Output:** Detailed report including:

1. **Inefficient Cart.get_total_price()**
   - Location: models.py:55-60
   - Problem: O(n×m) complexity
   - Solution: Direct multiplication
   - Expected improvement: 10-50x faster

2. **Unnecessary sorting in User.add_order()**
   - Location: models.py:86-88
   - Problem: O(n log n) on every insertion
   - Solution: Sort only when needed
   - Expected improvement: Significantly faster

3. **Inefficient User.get_order_history()**
   - Location: models.py:90-91
   - Problem: Unnecessary list copy
   - Solution: Return direct reference
   - Expected improvement: Minor memory savings

4. **Unused instance variables**
   - Location: models.py:83-84
   - Problem: Wasted memory
   - Solution: Remove unused attributes
   - Expected improvement: Reduced memory footprint

5. **time.sleep() in PaymentGateway**
   - Location: models.py:139
   - Problem: Artificial 0.1s delay
   - Solution: Remove delay
   - Expected improvement: 100ms faster per transaction

6. **Repeated imports in PaymentGateway**
   - Location: models.py:135-137
   - Problem: Imports in function
   - Solution: Module-level imports
   - Expected improvement: Minor function call speedup

7. **Linear search in add_to_cart**
   - Location: app.py:62-66
   - Problem: Manual loop vs helper function
   - Solution: Use existing helper
   - Expected improvement: Better maintainability

**Report Summary:**
- High Impact: 1 issue
- Medium Impact: 2 issues  
- Low Impact: 4 issues
- Total Issues: 7

---

## Test Execution Guide

### Running All Tests

#### Complete Test Suite
```bash
# Run all 83 tests with coverage
./run_tests.sh
```

#### Individual Test Files
```bash
# Unit tests only (35 tests)
python -m pytest tests/test_models.py -v

# Integration tests only (38 tests)
python -m pytest tests/test_app.py -v

# Performance tests only (10 tests)
python -m pytest tests/test_performance.py -v
```

### Running Specific Test Cases

#### By Test Class
```bash
# Test only Cart functionality
python -m pytest tests/test_models.py::TestCart -v

# Test only authentication
python -m pytest tests/test_app.py::TestUserAuthentication -v

# Test only cart performance
python -m pytest tests/test_performance.py::TestCartPerformance -v
```

#### By Individual Test
```bash
# Test specific bug
python -m pytest tests/test_models.py::TestCart::test_update_quantity_to_zero -v

# Test specific performance issue
python -m pytest tests/test_performance.py::TestCartPerformance::test_get_total_price_performance_inefficient -v
```

#### By Test Markers
```bash
# Run only unit tests
python -m pytest -m unit -v

# Run only integration tests  
python -m pytest -m integration -v

# Run only performance tests
python -m pytest -m performance -v

# Skip slow tests
python -m pytest -m "not slow" -v
```

### Coverage Analysis

#### Generate Coverage Report
```bash
# HTML coverage report
./run_coverage.sh
open htmlcov/index.html

# Terminal coverage report
python -m pytest --cov=. --cov-report=term-missing

# XML coverage for CI/CD
python -m pytest --cov=. --cov-report=xml
```

#### Coverage by Module
```bash
# Coverage for models only
python -m pytest tests/test_models.py --cov=models --cov-report=term-missing

# Coverage for app only  
python -m pytest tests/test_app.py --cov=app --cov-report=term-missing
```

---

## Test Data and Fixtures

### Standard Test Data

#### Books Used in Tests
```python
BOOKS = [
    Book("The Great Gatsby", "Fiction", 10.99, "/images/books/the_great_gatsby.jpg"),
    Book("1984", "Dystopia", 8.99, "/images/books/1984.jpg"),
    Book("I Ching", "Traditional", 18.99, "/images/books/I-Ching.jpg"),
    Book("Moby Dick", "Adventure", 12.49, "/images/books/moby_dick.jpg")
]
```

#### Test Users
```python
# Demo user (pre-existing)
demo_user = User("demo@bookstore.com", "demo123", "Demo User", "123 Demo Street")

# Test user (created in tests)
test_user = User("testuser@example.com", "testpass123", "Test User", "123 Test St")
```

#### Test Orders
```python
order = Order(
    order_id="TEST123",
    user_email="test@example.com",
    items=[cart_item],
    shipping_info={"name": "Test", "address": "123 Test St"},
    payment_info={"method": "credit_card", "transaction_id": "TXN123"},
    total_amount=10.99
)
```

### Payment Test Data

#### Successful Payment
```python
payment_info = {
    "payment_method": "credit_card",
    "card_number": "4532123456789012",
    "expiry_date": "12/25",
    "cvv": "123"
}
```

#### Failed Payment (ends in 1111)
```python
payment_info = {
    "payment_method": "credit_card", 
    "card_number": "4532123456781111",
    "expiry_date": "12/25",
    "cvv": "123"
}
```

#### PayPal Payment
```python
payment_info = {
    "payment_method": "paypal",
    "paypal_email": "user@paypal.com"
}
```

### Discount Codes

#### Valid Codes
- `SAVE10` - 10% discount
- `WELCOME20` - 20% discount

#### Test Cases
- `save10` - Should work but doesn't (case-sensitivity bug)
- `INVALID` - Invalid code
- `""` - Empty code

---

## Expected Results and Coverage

### Test Success Criteria

#### All Tests Should Pass
```
tests/test_models.py::TestBook::test_book_initialization ✓
tests/test_models.py::TestBook::test_book_with_zero_price ✓
tests/test_models.py::TestBook::test_book_with_negative_price ✓
...
tests/test_performance.py::PerformanceSummary::test_generate_performance_report ✓

================================= 83 passed =================================
```

#### Coverage Targets
- **Overall Coverage:** ≥88%
- **Models Coverage:** ≥95%
- **Routes Coverage:** ≥90%
- **Critical Paths:** 100%

### Bug Detection Results

#### Expected Bug Discoveries
The tests are designed to identify these intentional bugs:

1. **Cart quantity update to zero** - TC-015, TC-047
2. **Case-sensitive discount codes** - TC-057
3. **Invalid quantity input crashes** - TC-042  
4. **Email case-sensitivity** - TC-062
5. **Missing payment validation** - TC-033, TC-034
6. **Performance inefficiencies** - TC-075, TC-079, TC-082

#### Performance Issue Identification
Tests should identify these performance problems:

1. **Cart total calculation** - 50x improvement possible
2. **Order sorting** - 18x improvement possible  
3. **Payment delays** - 100ms improvement possible
4. **Memory waste** - Unused variables
5. **Code quality** - Better structure needed

### Coverage Report Structure

#### HTML Report (`htmlcov/index.html`)
- **Overview:** Total coverage percentage
- **File-by-File:** Coverage for each module
- **Line-by-Line:** Highlighting of uncovered lines
- **Branch Coverage:** Conditional branch analysis

#### Terminal Report
```
Name                Stmts   Miss  Cover   Missing
-------------------------------------------------
app.py                156     18    88%   45-47, 89-91, 156-158
models.py             98      5     95%   23, 67, 134-135  
-------------------------------------------------
TOTAL                 254     23    91%
```

#### XML Report (`coverage.xml`)
- CI/CD integration format
- Machine-readable results
- Trend tracking capability

---

## Test Maintenance

### Adding New Tests

#### Test Naming Convention
```python
def test_[component]_[action]_[condition]:
    """Clear description of what is being tested"""
```

#### Test Structure (AAA Pattern)
```python
def test_cart_adds_book_successfully(self):
    """Test that a book is successfully added to cart"""
    # Arrange
    cart = Cart()
    book = Book("Test", "Fiction", 10.99, "/image.jpg")
    
    # Act  
    cart.add_book(book, 1)
    
    # Assert
    self.assertFalse(cart.is_empty())
    self.assertEqual(cart.get_total_items(), 1)
```

### Test Dependencies

#### Required Setup
```python
def setUp(self):
    """Set up test fixtures before each test"""
    self.cart = Cart()
    self.book1 = Book("Book 1", "Fiction", 10.99, "/image1.jpg")
    self.app = app.test_client()
    self.app.config['TESTING'] = True
```

#### Cleanup
```python  
def tearDown(self):
    """Clean up after each test"""
    cart.clear()
    # Remove test users
    if "test@example.com" in users:
        del users["test@example.com"]
```

---

## Troubleshooting

### Common Test Issues

#### Tests Failing Locally
1. **Clear pytest cache:** `rm -rf .pytest_cache __pycache__`
2. **Reinstall dependencies:** `pip install -r requirements.txt --force-reinstall`
3. **Check Python version:** Should be 3.9+

#### Coverage Not Accurate
1. **Clear coverage data:** `coverage erase`
2. **Run fresh:** `coverage run -m pytest tests/`
3. **Generate report:** `coverage report`

#### Performance Tests Inconsistent
- Run multiple times for average
- Close other applications  
- Use dedicated test environment

### Test Environment Setup

#### Required Dependencies
```
pytest>=7.4.3
pytest-cov>=4.1.0
pytest-flask>=1.3.0
coverage>=7.3.2
flask>=3.0.3
```

#### Configuration Files
- `pytest.ini` - Test discovery and options
- `.coveragerc` - Coverage measurement settings
- `requirements.txt` - All dependencies

---

## Conclusion

This test suite provides comprehensive coverage of the Online Bookstore Flask application with 83 test cases covering:

- ✅ **Unit Tests (35)** - All model classes thoroughly tested
- ✅ **Integration Tests (38)** - All routes and workflows validated  
- ✅ **Performance Tests (10)** - Critical operations profiled and optimized

The tests successfully identify 6 intentional bugs and 7 performance issues, providing a solid foundation for quality assurance and continuous improvement.

**Total Test Coverage: 88%+ with detailed reporting and CI/CD integration.**
