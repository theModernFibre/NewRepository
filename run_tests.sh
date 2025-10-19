#!/bin/bash
# Script to run all tests with coverage

echo "======================================"
echo "Running Online Bookstore Test Suite"
echo "======================================"
echo ""

# Run unit tests
echo "1. Running Unit Tests (Models)..."
python -m pytest tests/test_models.py -v --cov=models --cov-report=term-missing

echo ""
echo "2. Running Integration Tests (Flask Routes)..."
python -m pytest tests/test_app.py -v --cov=app --cov-append --cov-report=term-missing

echo ""
echo "3. Running Performance Tests..."
python -m pytest tests/test_performance.py -v

echo ""
echo "4. Generating Coverage Report..."
python -m pytest tests/ --cov=. --cov-report=html --cov-report=term --cov-report=xml

echo ""
echo "======================================"
echo "Test Suite Complete!"
echo "======================================"
echo ""
echo "Coverage report generated in htmlcov/index.html"
echo ""

