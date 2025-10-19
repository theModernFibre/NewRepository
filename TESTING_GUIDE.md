# Testing and CI/CD Implementation Guide

## Quick Start

### Installation

1. **Create virtual environment:**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

### Running Tests

#### Option 1: Run all tests with coverage
```bash
chmod +x run_tests.sh
./run_tests.sh
```

#### Option 2: Run specific test suites

**Unit Tests:**
```bash
python -m pytest tests/test_models.py -v
```

**Integration Tests:**
```bash
python -m pytest tests/test_app.py -v
```

**Performance Tests:**
```bash
python -m pytest tests/test_performance.py -v
```

#### Option 3: Run with coverage report
```bash
chmod +x run_coverage.sh
./run_coverage.sh
```

Then open `htmlcov/index.html` in your browser.

### Running the Application

**Original version (with bugs):**
```bash
python app.py
```

**Improved version (with fixes):**
```bash
python app_improved.py
```

Visit: http://127.0.0.1:5000

## Test Structure

```
tests/
├── __init__.py
├── test_models.py          # 35 unit tests for models
├── test_app.py             # 38 integration tests for routes
└── test_performance.py     # 10 performance tests
```

## Coverage Reports

After running tests with coverage, you'll find:

- **HTML Report:** `htmlcov/index.html` - Interactive coverage visualization
- **Terminal Report:** Printed to console with missing lines
- **XML Report:** `coverage.xml` - For CI/CD integration

## CI/CD Pipeline

The GitHub Actions pipeline runs automatically on:
- Pushes to `main` or `develop` branches
- Pull requests to `main` or `develop`
- Manual workflow dispatch

### Pipeline Jobs

1. **Test** (Matrix: Python 3.9-3.12)
   - Unit tests
   - Integration tests
   - Performance tests
   - Coverage upload

2. **Code Quality**
   - Flake8 linting
   - Black formatting check
   - Pylint static analysis

3. **Security Scan**
   - Bandit security analysis
   - Safety dependency check

4. **Coverage Report**
   - Generate HTML/XML reports
   - Upload artifacts
   - Comment on PRs

5. **Performance Benchmark**
   - Run performance tests
   - Upload results

6. **Build Status**
   - Summarize results

## Performance Testing

### Running Profiling

```bash
python -m pytest tests/test_performance.py -v -s
```

The `-s` flag shows profiling output.

### Comparing Performance

The performance tests automatically compare:
- Inefficient vs optimized implementations
- Before and after metrics
- Complexity analysis

## Code Quality Checks

### Linting
```bash
flake8 app.py models.py --max-line-length=120
```

### Formatting
```bash
black --check app.py models.py --line-length=120
```

### Static Analysis
```bash
pylint app.py models.py
```

## Test Markers

Tests are organized with markers:

```bash
# Run only unit tests
pytest -m unit

# Run only integration tests
pytest -m integration

# Run only performance tests
pytest -m performance

# Skip slow tests
pytest -m "not slow"
```

## Writing New Tests

### Unit Test Example

```python
def test_new_feature(self):
    """Test description"""
    # Arrange
    cart = Cart()
    book = Book("Test", "Fiction", 10.99, "/image.jpg")
    
    # Act
    cart.add_book(book, 2)
    
    # Assert
    self.assertEqual(cart.get_total_items(), 2)
```

### Integration Test Example

```python
def test_new_route(self):
    """Test new route"""
    response = self.client.post('/new-route', data={
        'field': 'value'
    }, follow_redirects=True)
    
    self.assertEqual(response.status_code, 200)
    self.assertIn(b'Expected text', response.data)
```

## Troubleshooting

### Tests Failing Locally

1. **Clear pytest cache:**
```bash
rm -rf .pytest_cache __pycache__
```

2. **Reinstall dependencies:**
```bash
pip install -r requirements.txt --force-reinstall
```

3. **Check Python version:**
```bash
python --version  # Should be 3.9+
```

### Coverage Not Showing

Ensure `.coveragerc` exists and run:
```bash
coverage erase
coverage run -m pytest tests/
coverage report
coverage html
```

### CI Pipeline Failing

1. Check the GitHub Actions tab in your repository
2. Review the logs for failed jobs
3. Run the same commands locally
4. Fix issues and push again

## Best Practices

1. **Run tests before committing:**
```bash
./run_tests.sh
```

2. **Check coverage:**
```bash
./run_coverage.sh
```

3. **Format code:**
```bash
black app.py models.py
```

4. **Check for issues:**
```bash
flake8 app.py models.py
```

5. **Create meaningful test names:**
- ✅ `test_cart_removes_item_when_quantity_zero`
- ❌ `test_cart_1`

6. **Follow AAA pattern:**
- Arrange (setup)
- Act (execute)
- Assert (verify)

## Additional Resources

- **Comprehensive Report:** See `COMPREHENSIVE_TEST_REPORT.md`
- **Bug List:** See `INSTRUCTOR_BUGS_LIST.md` (instructor only)
- **Project Summary:** See `PROJECT_SUMMARY.md`
- **README:** See `README.md`

## Support

For questions or issues:
1. Check this guide
2. Review test examples
3. Check CI/CD logs
4. Consult the comprehensive report

