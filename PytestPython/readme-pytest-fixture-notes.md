# Pytest Notes

## Table of Contents

- Running Pytest Tests
- Test Discovery
- Fixtures
  - Fixture Scope
  - Common Uses of Fixtures
- Markers
- Pytest BDD
- Useful Commands
- Personal Revision References

---

# Running Pytest Tests

Navigate to the pytest test directory:

```bash
cd PytestPython\PytestPython\pytestDir
```

Run all tests:

```bash
pytest
```

Run a single test with logs (`-s`) using two colons:

```bash
pytest test_PyTestValidation.py::test_initialCheck -s
```

Run with verbose output:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest test_example.py
```

Run tests marked as smoke:

```bash
pytest -m smoke
```

Show print statements and logs:

```bash
pytest -s
```

Example:

```bash
PytestPython\PytestPython\pytestDir> pytest test_PyTestValidation.py -s
```

Test files are located under:

```text
PytestPython\PytestPython\pytestDir
```

---

# Pytest

## Test Discovery

Pytest automatically discovers:

- Files starting with `test_`
- Functions starting with `test_`

Example:

```python
def test_login():
    pass
```

Reference:

```text
Repo\PlayWrightAutomation\PytestPython\PytestPython\playwright> pytest
```

---

# Fixtures

Fixtures are reusable setup and teardown methods.

## Fixture Scope

### Function Scope (Default)

Runs before every test function.

```python
@pytest.fixture(scope="function")
```

### Module Scope

Runs once per file.

```python
@pytest.fixture(scope="module")
```

### Class Scope

Runs once per class.

```python
@pytest.fixture(scope="class")
```

### Session Scope

Runs once for the entire execution.

```python
@pytest.fixture(scope="session")
```

## Common Uses of Fixtures

### a. Setup Steps

Used for:

- Browser initialization
- Test data setup
- API client creation

Reference:

```text
PytestPython\pytestDir\conftest.py
```

### b. Pass Data / Values to Tests

Fixtures can return values and objects to test methods.

Reference:

```text
PytestPython\pytestDir\test_fixtureData.py
```

### c. Setup and Teardown using `yield`

`yield` separates setup and teardown within the same fixture.

Example:

```python
@pytest.fixture
def setup():
    print("Setup")
    yield
    print("Teardown")
```

Execution Flow:

```text
Setup
Test Execution
Teardown
```

Reference:

```text
PytestPython\pytestDir\test_PyTestValidation.py
```

### d. Display Logs and Print Statements

```bash
pytest -s
```

Example:

```bash
PytestPython\PytestPython\pytestDir> pytest test_PyTestValidation.py -s
```

---

# Markers

## Skip a Test

Use `@pytest.mark.skip` to skip a test during execution.

```python
@pytest.mark.skip
def test_setup1():
    print("Skipped")
```

## Add a Smoke Test

Use a custom marker to identify smoke tests.

```python
@pytest.mark.smoke
def test_setup2():
    print("Smoke")
```

## Run Smoke Tests

```bash
pytest -m smoke
```

Example:

```bash
PytestPython\pytestDir> pytest -m smoke -s
```

Reference:

```text
playwright\test_Network1.py
playwright\test_framework_web_api.py
```

### Register Custom Markers

To avoid warnings such as:

```text
PytestUnknownMarkWarning: Unknown pytest.mark.smoke
```

Add the marker to `pytest.ini`:

```ini
[pytest]
markers =
    smoke: smoke test cases
```

---

# Pytest BDD

Install:

```bash
pip install pytest-bdd
```

Reference:

```text
test_pytest-bddTest.py
```

Imports:

```python
from pytest_bdd import given, when, then, parsers, scenarios
```

---

# Useful Commands

```bash
pytest
pytest -v
pytest -s
pytest -m smoke
pytest test_example.py
pytest --version
```

---

# Personal Revision References

## Fixtures

```text
PytestPython\pytestDir\test_PyTestValidation.py
PytestPython\pytestDir\test_fixtureData.py
PytestPython\pytestDir\conftest.py
```

## Markers

```text
playwright\test_Network1.py
playwright\test_framework_web_api.py
```

## BDD

```text
test_pytest-bddTest.py
```

---

# Interview Nuggets

## Fixtures

**Q: What is the default fixture scope?**

A: `function`

**Q: Difference between module and session scope?**

A:
- Module scope runs once per file.
- Session scope runs once per entire test execution.

**Q: Why use `yield` in fixtures?**

A: It allows setup and teardown logic to exist in the same fixture.

## Markers

**Q: How do you execute only smoke tests?**

```bash
pytest -m smoke
```

**Q: How do you skip a test?**

```python
@pytest.mark.skip
```

**Q: How do you skip a test conditionally?**

```python
@pytest.mark.skipif(condition, reason="Reason")
```

Example:

```python
import sys
import pytest

@pytest.mark.skipif(
    sys.platform == "win32",
    reason="Not supported on Windows"
)
def test_example():
    pass
```

**Q: Difference between Smoke and Regression testing?**

- Smoke tests validate critical functionality quickly.
- Regression tests validate complete application behavior.

## Test Discovery

**Q: How does pytest discover tests?**

A:
- Files start with `test_`
- Functions start with `test_`

Example:

```python
def test_login():
    pass
```