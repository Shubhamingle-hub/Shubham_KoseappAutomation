# KoseApp Playwright Automation

## Running the tests

Install dependencies with `pip install -r requirements.txt`. Set `KOSEAPP_EMAIL` and `KOSEAPP_PASSWORD` in the environment before running the test suite. The test URL defaults to `https://dev.koseapp.com/`; override it with `KOSEAPP_TEST_URL` when needed.

In PowerShell:

```powershell
$env:KOSEAPP_EMAIL = "<test-account-email>"
$env:KOSEAPP_PASSWORD = "<test-account-password>"
pytest
```

For CI, configure the same credential names as repository secrets. Do not commit account credentials to source files.
