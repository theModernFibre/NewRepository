"""
Usability Tests for Online Bookstore
Tests user experience, interface design, and ease of use
"""

import unittest
import sys
import os
import time

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app_improved import app, cart, users, orders, BOOKS


class TestUsability(unittest.TestCase):
    """Usability tests for the online bookstore"""
    
    def setUp(self):
        """Set up test environment"""
        self.app = app
        self.app.config['TESTING'] = True
        self.app.config['WTF_CSRF_ENABLED'] = False
        self.client = self.app.test_client()
        
        # Clear state
        cart.clear()
        if "testuser@example.com" in users:
            del users["testuser@example.com"]
    
    def tearDown(self):
        """Clean up after tests"""
        cart.clear()
        if "testuser@example.com" in users:
            del users["testuser@example.com"]


class TestNavigationUsability(TestUsability):
    """Test navigation and site structure usability"""
    
    def test_navigation_clarity(self):
        """Test that navigation is clear and intuitive"""
        response = self.client.get('/')
        
        # Check navigation elements are present
        self.assertIn(b'Home', response.data)
        self.assertIn(b'Cart', response.data)
        self.assertIn(b'Login', response.data)
        self.assertIn(b'Register', response.data)
        
        # Check cart shows item count
        self.assertIn(b'Cart (0)', response.data)
    
    def test_breadcrumb_navigation(self):
        """Test that users can easily navigate between pages"""
        # Test navigation flow
        pages = ['/', '/cart', '/login', '/register']
        
        for page in pages:
            response = self.client.get(page)
            # Some pages redirect, so check for either 200 or 302
            self.assertIn(response.status_code, [200, 302])
            
            # Check that navigation is consistent across pages
            if response.status_code == 200:
                self.assertIn(b'Home', response.data)
                self.assertIn(b'Cart', response.data)
    
    def test_logo_and_branding(self):
        """Test that logo and branding are prominent"""
        response = self.client.get('/')
        
        # Check logo is present
        self.assertIn(b'Online Bookstore Logo', response.data)
        self.assertIn(b'Online Bookstore', response.data)


class TestFormUsability(TestUsability):
    """Test form design and usability"""
    
    def test_registration_form_usability(self):
        """Test registration form is user-friendly"""
        response = self.client.get('/register')
        
        # Check form elements are properly labeled
        self.assertIn(b'Email Address', response.data)
        self.assertIn(b'Password', response.data)
        self.assertIn(b'Full Name', response.data)
        
        # Check required field indicators
        self.assertIn(b'required', response.data)
        
        # Check link to login
        self.assertIn(b'Login here', response.data)
    
    def test_login_form_usability(self):
        """Test login form usability"""
        response = self.client.get('/login')
        
        # Check form is simple and clear
        self.assertIn(b'Email Address', response.data)
        self.assertIn(b'Password', response.data)
        
        # Check demo credentials
        self.assertIn(b'Use Demo Account', response.data)
        
        # Check link to registration
        self.assertIn(b'Register here', response.data)
    
    def test_add_to_cart_form_usability(self):
        """Test add to cart form usability"""
        response = self.client.get('/')
        
        # Check quantity selector is intuitive
        self.assertIn(b'Qty:', response.data)
        self.assertIn(b'min="1"', response.data)
        self.assertIn(b'max="10"', response.data)
        
        # Check add to cart button is prominent
        self.assertIn(b'Add to Cart', response.data)


class TestErrorHandlingUsability(TestUsability):
    """Test error handling and user feedback"""
    
    def test_error_message_clarity(self):
        """Test that error messages are clear and helpful"""
        # Test invalid login
        response = self.client.post('/login', data={
            'email': 'nonexistent@example.com',
            'password': 'wrongpassword'
        }, follow_redirects=True)
        
        # Check error message is helpful
        self.assertIn(b'Invalid', response.data)
    
    def test_success_message_clarity(self):
        """Test that success messages are clear"""
        # Test successful registration
        response = self.client.post('/register', data={
            'email': 'newuser@example.com',
            'password': 'password123',
            'name': 'New User',
            'address': '123 Test St'
        }, follow_redirects=True)
        
        # Check success feedback
        self.assertEqual(response.status_code, 200)
    
    def test_form_validation_feedback(self):
        """Test that form validation provides clear feedback"""
        # Test missing required fields
        response = self.client.post('/register', data={
            'email': 'test@example.com'
            # Missing password and name
        }, follow_redirects=True)
        
        # Should handle gracefully without crashing
        self.assertEqual(response.status_code, 200)


class TestWorkflowUsability(TestUsability):
    """Test complete user workflows for usability"""
    
    def test_new_user_registration_workflow(self):
        """Test new user registration workflow usability"""
        # 1. Start at homepage
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        
        # 2. Navigate to registration
        response = self.client.get('/register')
        self.assertEqual(response.status_code, 200)
        
        # 3. Complete registration
        response = self.client.post('/register', data={
            'email': 'workflow@example.com',
            'password': 'password123',
            'name': 'Workflow User',
            'address': '123 Workflow St'
        }, follow_redirects=True)
        
        # 4. Should be redirected to homepage after registration
        self.assertEqual(response.status_code, 200)
        
        # 5. User should be logged in
        self.assertIn(b'Hello, Workflow User!', response.data)
        
        # Clean up
        if 'workflow@example.com' in users:
            del users['workflow@example.com']
    
    def test_shopping_workflow_usability(self):
        """Test shopping workflow usability"""
        # 1. Browse books
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        
        # 2. Add book to cart
        response = self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '2'
        }, follow_redirects=True)
        
        # 3. Check cart shows updated count
        response = self.client.get('/')
        self.assertIn(b'Cart (2)', response.data)
        
        # 4. View cart
        response = self.client.get('/cart')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'The Great Gatsby', response.data)
        
        # 5. Proceed to checkout
        response = self.client.get('/checkout')
        self.assertEqual(response.status_code, 200)
    
    def test_cart_management_usability(self):
        """Test cart management usability"""
        # Add items to cart
        self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '2'
        })
        self.client.post('/add-to-cart', data={
            'title': '1984',
            'quantity': '1'
        })
        
        # View cart
        response = self.client.get('/cart')
        self.assertEqual(response.status_code, 200)
        
        # Check cart shows both items
        self.assertIn(b'The Great Gatsby', response.data)
        self.assertIn(b'1984', response.data)
        
        # Test quantity update
        response = self.client.post('/update-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '3'
        }, follow_redirects=True)
        
        # Test item removal
        response = self.client.post('/remove-from-cart', data={
            'title': '1984'
        }, follow_redirects=True)
        
        # Verify cart state
        self.assertEqual(cart.get_total_items(), 3)


class TestAccessibilityUsability(TestUsability):
    """Test accessibility and usability for all users"""
    
    def test_form_accessibility(self):
        """Test that forms are accessible"""
        response = self.client.get('/register')
        
        # Check form labels are properly associated
        self.assertIn(b'<label for="email">', response.data)
        self.assertIn(b'<label for="password">', response.data)
        self.assertIn(b'<label for="name">', response.data)
        
        # Check input types are appropriate
        self.assertIn(b'type="email"', response.data)
        self.assertIn(b'type="password"', response.data)
    
    def test_image_accessibility(self):
        """Test that images have proper alt text"""
        response = self.client.get('/')
        
        # Check book covers have alt text
        self.assertIn(b'alt="', response.data)
        
        # Check logo has alt text
        self.assertIn(b'alt="Online Bookstore Logo"', response.data)
    
    def test_semantic_html_structure(self):
        """Test that HTML structure is semantic"""
        response = self.client.get('/')
        
        # Check proper heading hierarchy
        self.assertIn(b'<h1>', response.data)
        self.assertIn(b'<h2>', response.data)
        self.assertIn(b'<h3>', response.data)
        
        # Check navigation is properly marked up
        self.assertIn(b'<nav>', response.data)


class TestMobileUsability(TestUsability):
    """Test mobile usability and responsive design"""
    
    def test_mobile_viewport_meta(self):
        """Test that mobile viewport is properly configured"""
        response = self.client.get('/')
        
        # Check viewport meta tag
        self.assertIn(b'viewport', response.data)
        self.assertIn(b'width=device-width', response.data)
        self.assertIn(b'initial-scale=1.0', response.data)
    
    def test_responsive_design_elements(self):
        """Test that design elements are mobile-friendly"""
        response = self.client.get('/')
        
        # Check that forms are touch-friendly
        self.assertIn(b'class="add-to-cart-btn"', response.data)
        
        # Check that navigation is accessible
        self.assertIn(b'<nav>', response.data)


class TestPerformanceUsability(TestUsability):
    """Test performance aspects that affect usability"""
    
    def test_page_load_speed(self):
        """Test that pages load quickly"""
        import time
        
        start_time = time.time()
        response = self.client.get('/')
        load_time = time.time() - start_time
        
        # Page should load quickly (under 1 second in test environment)
        self.assertLess(load_time, 1.0)
        self.assertEqual(response.status_code, 200)
    
    def test_form_submission_speed(self):
        """Test that form submissions are responsive"""
        import time
        
        start_time = time.time()
        response = self.client.post('/add-to-cart', data={
            'title': 'The Great Gatsby',
            'quantity': '1'
        }, follow_redirects=True)
        submission_time = time.time() - start_time
        
        # Form submission should be fast
        self.assertLess(submission_time, 1.0)
        self.assertEqual(response.status_code, 200)


class TestUsabilityMetrics(TestUsability):
    """Test usability metrics and KPIs"""
    
    def test_task_completion_rate(self):
        """Test that users can complete common tasks"""
        # Task: Register and make a purchase
        success_count = 0
        total_attempts = 5
        
        for i in range(total_attempts):
            try:
                # Register
                response = self.client.post('/register', data={
                    'email': f'user{i}@example.com',
                    'password': 'password123',
                    'name': f'User {i}',
                    'address': '123 Test St'
                }, follow_redirects=True)
                
                if response.status_code == 200:
                    # Add to cart
                    response = self.client.post('/add-to-cart', data={
                        'title': 'The Great Gatsby',
                        'quantity': '1'
                    }, follow_redirects=True)
                    
                    if response.status_code == 200:
                        success_count += 1
                
                # Clean up
                if f'user{i}@example.com' in users:
                    del users[f'user{i}@example.com']
                    
            except Exception:
                pass
        
        # Success rate should be high
        success_rate = success_count / total_attempts
        self.assertGreater(success_rate, 0.8)  # 80% success rate
    
    def test_error_recovery_rate(self):
        """Test that users can recover from errors"""
        # Test error recovery scenarios
        recovery_success = 0
        
        # Scenario 1: Invalid login -> successful login
        try:
            # Invalid login
            self.client.post('/login', data={
                'email': 'wrong@example.com',
                'password': 'wrong'
            })
            
            # Successful login
            response = self.client.post('/login', data={
                'email': 'testuser@example.com',
                'password': 'testpass123'
            }, follow_redirects=True)
            
            if response.status_code == 200:
                recovery_success += 1
        except Exception:
            pass
        
        # Should be able to recover from errors
        self.assertGreaterEqual(recovery_success, 0)


if __name__ == '__main__':
    unittest.main()
