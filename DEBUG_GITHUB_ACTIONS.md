  # Debugging GitHub Actions Failures

## How to Find the Error

### Step 1: Navigate to Actions
Go to: https://github.com/theModernFibre/pushOnlineBookstoreYMLTest/actions

### Step 2: Click on Failed Workflow
Click on the workflow run with the ❌ red X mark

### Step 3: Identify Failed Job
Look at the job list. Common failures:

```
✅ test (Python 3.10)
❌ test (Python 3.11)  ← Click this one
✅ code-quality
❌ coverage-report     ← Or this one
```

### Step 4: Click on Failed Job
Click on the job with ❌ to see details

### Step 5: Expand Failed Step
Click on the step that shows ❌ to see error logs

---

## Common Errors and Solutions

### Error 1: "pytest: command not found"
**Cause:** Dependencies not installed
**Fix:** Verify requirements.txt is in repo

### Error 2: "ERROR: unrecognized arguments: --cov"
**Cause:** pytest-cov not installed
**Fix:** Add to requirements.txt:
```
pytest-cov==4.1.0
```

### Error 3: "ModuleNotFoundError: No module named 'flask'"
**Cause:** requirements.txt not found or not read
**Fix:** Ensure requirements.txt is committed:
```bash
git add requirements.txt
git commit -m "Add requirements.txt"
git push
```

### Error 4: "Tests failed"
**Cause:** Test failures prevent coverage
**Current Fix:** We already added `if: always()` so this shouldn't block coverage

### Error 5: "Path does not exist: htmlcov/"
**Cause:** Coverage report wasn't generated
**Fix:** Tests must run before coverage generates

### Error 6: Upload artifact v3 deprecated
**Cause:** Using old action version
**Current Fix:** Already updated to v4

---

## Quick Checklist

Run these commands locally to verify:

```bash
# 1. Check requirements.txt exists
cat requirements.txt

# 2. Verify pytest-cov is listed
grep pytest-cov requirements.txt

# 3. Test locally
python3 -m pytest tests/ --cov=. --cov-report=html

# 4. Verify htmlcov created
ls htmlcov/

# 5. Check git status
git status

# 6. Ensure everything is committed
git add .
git commit -m "Ensure all files committed"
git push
```

---

## What to Send Me

Copy and paste:

1. **The error message** from GitHub Actions (the red text)
2. **Which job failed** (test? coverage-report? other?)
3. **Which step failed** (Install dependencies? Run tests? Upload artifacts?)

Example:
```
Job: coverage-report
Step: Generate full coverage report
Error: ERROR: usage: __main__.py [options]
__main__.py: error: unrecognized arguments: --cov=.
```

---

## Temporary Workaround

If you need coverage NOW, you have it locally:

```bash
# Generate locally
python3 -m pytest tests/ --cov=. --cov-report=html

# Open report
open htmlcov/index.html

# This is the SAME report GitHub would generate
```

The local report is just as valid as the GitHub one!

