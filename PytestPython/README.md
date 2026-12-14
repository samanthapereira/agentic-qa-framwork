# Playwright Python Automation Framework

A UI test automation framework using Playwright, Python, and Pytest.

## 1. Run Tests

Run all tests:
```bash
pytest -s --headed
```

Run a specific test:
```bash
pytest -s --headed -k <test_name>
```

Run a specific test file:
```bash
pytest -s --headed test_file.py
```

Run with detailed traceback:
```bash
pytest -s --headed -k test_AlertFrameValidation --tb=long
```

Run with detailed traceback and verbose output:
```bash
pytest -s --headed -k test_AlertFrameValidation --tb=long -vv
```

### Pytest Command-Line Options

| Option | Description |
|---|---|
| `-s` | Show print statements |
| `-k` | Filter tests by keyword |
| `--headed` | Run with a visible browser |
| `--tb=long` | Display detailed traceback |
| `-vv` | Display verbose test output |

## 2. Python Debugging (PDB)

Add a breakpoint at the desired location in the test:
```python
breakpoint()
```

### PDB Commands

| Command | Description |
|---|---|
| `p variable` | Inspect variable value |
| `n` | Execute the next line |
| `s` | Step into a function |
| `c` | Continue execution |
| `q` | Quit debugging |

## 3. Playwright Debugging

### Windows CMD

Enable Playwright Inspector:
```cmd
set PWDEBUG=1
pytest -s --headed -k test_AlertFrameValidation
```

Disable debug mode:
```cmd
set PWDEBUG=
```

### Windows PowerShell

Enable Playwright Inspector:
```powershell
$env:PWDEBUG="1"
pytest -s --headed -k test_AlertFrameValidation
```

Disable debug mode:
```powershell
Remove-Item Env:PWDEBUG
```

## 4. Future Enhancements

- AI-powered test generation
- Intelligent locator self-healing
- Automated test failure analysis
- Automated defect reporting and JIRA integration
- LLM evaluation framework
- Human-in-the-loop validation
- CI/CD integration
