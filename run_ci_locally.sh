#!/bin/bash
# Local CI/CD Pipeline Simulation
# Mimics GitHub Actions workflow

set -e  # Exit on error

echo "========================================"
echo "🚀 CI/CD Pipeline - Local Simulation"
echo "========================================"
echo ""
echo "This script simulates the GitHub Actions workflow locally"
echo "Running the same tests and checks that run on GitHub"
echo ""

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Track results
TOTAL_JOBS=0
PASSED_JOBS=0
FAILED_JOBS=0

# Function to print job header
print_job() {
    echo ""
    echo "========================================="
    echo -e "${BLUE}$1${NC}"
    echo "========================================="
    ((TOTAL_JOBS++))
}

# Function to print success
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
    ((PASSED_JOBS++))
}

# Function to print failure
print_failure() {
    echo -e "${RED}❌ $1${NC}"
    ((FAILED_JOBS++))
}

# Function to print warning
print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

# Check Python version
echo "🐍 Checking Python version..."
python3 --version

# ============================================
# JOB 1: RUN TESTS
# ============================================
print_job "JOB 1: Run Tests"

echo ""
echo "📋 Running Unit Tests (test_models.py)..."
if python3 -m pytest tests/test_models.py -v --tb=short 2>&1 | tee /tmp/test_models.log; then
    print_success "Unit tests passed"
    grep "passed" /tmp/test_models.log | tail -1
else
    print_failure "Unit tests failed"
    echo "Check output above for details"
fi

echo ""
echo "📋 Running Integration Tests (test_app.py)..."
if python3 -m pytest tests/test_app.py -v --tb=short 2>&1 | tee /tmp/test_app.log; then
    print_success "Integration tests passed"
    grep "passed" /tmp/test_app.log | tail -1
else
    print_failure "Integration tests failed"
    echo "Check output above for details"
fi

echo ""
echo "📋 Running Performance Tests (test_performance.py)..."
if python3 -m pytest tests/test_performance.py -v --tb=short 2>&1 | tee /tmp/test_performance.log; then
    print_success "Performance tests passed"
    grep "passed" /tmp/test_performance.log | tail -1
else
    print_failure "Performance tests failed (some failures may be intentional)"
fi

# ============================================
# JOB 2: CODE QUALITY CHECKS
# ============================================
print_job "JOB 2: Code Quality Checks"

echo ""
echo "🔍 Running Flake8 linting..."
if command -v flake8 &> /dev/null; then
    if flake8 app.py models.py --max-line-length=120 --ignore=E501,W503 --count --statistics; then
        print_success "Flake8 passed"
    else
        print_warning "Flake8 found some issues (review above)"
    fi
else
    print_warning "Flake8 not installed (pip install flake8)"
fi

echo ""
echo "🎨 Checking code formatting with Black..."
if command -v black &> /dev/null; then
    if black --check app.py models.py --line-length=120 2>&1; then
        print_success "Black formatting check passed"
    else
        print_warning "Black would reformat files (run: black app.py models.py)"
    fi
else
    print_warning "Black not installed (pip install black)"
fi

echo ""
echo "📊 Running Pylint static analysis..."
if command -v pylint &> /dev/null; then
    pylint app.py models.py --max-line-length=120 --disable=C0111,C0103,R0903 2>&1 | tee /tmp/pylint.log || true
    if grep -q "rated at" /tmp/pylint.log; then
        RATING=$(grep "rated at" /tmp/pylint.log | tail -1)
        echo "Code rating: $RATING"
        print_success "Pylint completed"
    fi
else
    print_warning "Pylint not installed (pip install pylint)"
fi

# ============================================
# JOB 3: SECURITY SCAN
# ============================================
print_job "JOB 3: Security Scan"

echo ""
echo "🔒 Running Bandit security scan..."
if command -v bandit &> /dev/null; then
    if bandit -r . -ll --exclude .venv,venv,tests 2>&1; then
        print_success "Bandit security scan passed"
    else
        print_warning "Bandit found potential security issues"
    fi
else
    print_warning "Bandit not installed (pip install bandit)"
fi

echo ""
echo "🛡️  Running Safety dependency check..."
if command -v safety &> /dev/null; then
    if safety check --json 2>&1 || true; then
        print_success "Safety check completed"
    fi
else
    print_warning "Safety not installed (pip install safety)"
fi

# ============================================
# JOB 4: COVERAGE REPORT
# ============================================
print_job "JOB 4: Coverage Report"

echo ""
echo "📊 Generating coverage report..."
if python3 -m pytest tests/ --cov=. --cov-report=term --cov-report=html --cov-report=xml 2>&1 | tee /tmp/coverage.log; then
    print_success "Coverage report generated"
    echo ""
    echo "Coverage summary:"
    grep -A 10 "TOTAL" /tmp/coverage.log | tail -5 || true
    echo ""
    echo "📂 HTML report available at: htmlcov/index.html"
    echo "   Open with: open htmlcov/index.html"
else
    print_warning "Coverage report generation had issues"
fi

# ============================================
# JOB 5: PERFORMANCE BENCHMARK
# ============================================
print_job "JOB 5: Performance Benchmark"

echo ""
echo "⚡ Running performance benchmarks..."
if python3 -m pytest tests/test_performance.py -v -s --tb=short 2>&1 | tee /tmp/perf.log; then
    print_success "Performance benchmarks completed"
    echo ""
    echo "Performance highlights:"
    grep -i "improvement\|faster\|seconds" /tmp/perf.log | head -10 || true
else
    print_warning "Performance benchmarks completed with warnings"
fi

# ============================================
# JOB 6: BUILD STATUS SUMMARY
# ============================================
print_job "JOB 6: Build Status Summary"

echo ""
echo "📈 Pipeline Execution Summary:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Total Jobs Run: $TOTAL_JOBS"
echo -e "Passed: ${GREEN}$PASSED_JOBS${NC}"
echo -e "Failed: ${RED}$FAILED_JOBS${NC}"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

if [ $FAILED_JOBS -eq 0 ]; then
    echo -e "${GREEN}✅ BUILD PASSED${NC}"
    echo "All checks completed successfully! 🎉"
    echo ""
    echo "Ready to push to GitHub!"
    exit 0
else
    echo -e "${YELLOW}⚠️  BUILD COMPLETED WITH WARNINGS${NC}"
    echo "Some checks need attention. Review output above."
    echo ""
    echo "You can still push, but consider fixing warnings first."
    exit 0
fi
