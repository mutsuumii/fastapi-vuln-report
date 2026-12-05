# Hardcoded credentials
# CWE-798 | Severity: HIGH
# File: tests/test_response_model_data_filter.py line 49

**Risk:** Credentials hardcoded in source. Anyone with repo access can extract them.

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
