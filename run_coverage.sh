#!/bin/bash
# Script to generate detailed coverage report

echo "Generating detailed coverage report..."

# Run all tests with coverage
python -m pytest tests/ -v \
    --cov=. \
    --cov-report=html \
    --cov-report=term-missing \
    --cov-report=xml \
    --cov-config=.coveragerc

echo ""
echo "Coverage report generated!"
echo "Open htmlcov/index.html in your browser to view detailed coverage report"
echo ""

# Display coverage summary
coverage report

# Generate coverage badge (if coverage-badge is installed)
if command -v coverage-badge &> /dev/null
then
    coverage-badge -o coverage.svg
    echo "Coverage badge generated: coverage.svg"
fi

