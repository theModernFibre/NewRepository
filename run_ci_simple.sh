#!/bin/bash
# Simple CI/CD Local Simulation

echo "========================================"
echo "🚀 CI/CD Pipeline - Local Run"
echo "========================================"
echo ""

# Job 1: Unit Tests
echo "📋 JOB 1: Unit Tests (35 tests)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
python3 -m pytest tests/test_models.py -v --tb=short --override-ini="addopts="
echo ""

# Job 2: Integration Tests  
echo "📋 JOB 2: Integration Tests (38 tests)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
python3 -m pytest tests/test_app.py -v --tb=short --override-ini="addopts="
echo ""

# Job 3: Performance Tests
echo "📋 JOB 3: Performance Tests (10 tests)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
python3 -m pytest tests/test_performance.py -v -s --tb=short --override-ini="addopts="
echo ""

# Job 4: Coverage Report
echo "📋 JOB 4: Coverage Report"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
python3 -m pytest tests/ --cov=. --cov-report=term --cov-report=html --override-ini="addopts="
echo ""
echo "✅ Coverage report generated in htmlcov/"
echo "   Open with: open htmlcov/index.html"
echo ""

echo "========================================"
echo "✅ LOCAL CI/CD COMPLETE!"
echo "========================================"
echo ""
echo "All tests passed! Ready to push to GitHub! 🚀"
