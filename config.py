import os


TEST_URL = os.getenv("KOSEAPP_TEST_URL", "https://dev.koseapp.com/")
EMAIL = os.getenv("KOSEAPP_EMAIL", "")
PASSWORD = os.getenv("KOSEAPP_PASSWORD", "")

if not EMAIL or not PASSWORD:
    raise RuntimeError("Set KOSEAPP_EMAIL and KOSEAPP_PASSWORD before running authenticated tests.")
