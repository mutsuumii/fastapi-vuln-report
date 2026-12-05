# Security audit: fastapi/fastapi

Date: 2026-12-05 | Auditor: [mutsuumii](https://github.com/mutsuumii)

## Summary

Found 2 issue(s): 2 high.

## Findings

### 1. [HIGH] Hardcoded credentials

**CWE-798** | `tests/test_response_model_data_filter.py` line 39

Credentials hardcoded in source. Anyone with repo access can extract them.

```
hashed_password="secrethashed",
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 2. [HIGH] Hardcoded credentials

**CWE-798** | `tests/test_response_model_data_filter.py` line 49

Credentials hardcoded in source. Anyone with repo access can extract them.

```
hashed_password="secrethashed",
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---
