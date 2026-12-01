# CodeAlpha — Secure Coding Review (Task 3)

**Language:** Python  
**Application reviewed:** A small, local SQLite user-lookup example  
**Scope:** Manual review of SQL construction, secret management, error handling, and debug configuration.

## Contents
- `report.docx` — review report, findings, recommendations, and remediation notes
- `src/vulnerable_demo.py` — intentionally insecure training sample (do not deploy)
- `src/secure_app.py` — remediated example
- `tests/test_secure_app.py` — basic tests for safe behavior
- `SECURITY_CHECKLIST.md` — review checklist

## Run the safe example
Use Python 3.10+.

```bash
python -m unittest discover -s tests -v
```

The tests create a temporary SQLite database and use synthetic records only. The demo does not connect to a network or access real accounts.

## Findings summary
- F-01 (High): SQL injection risk from string-built SQL — use parameterized queries.
- F-02 (High): Hard-coded secret — load secret from environment or a secrets manager; rotate any exposed real secret.
- F-03 (Medium): Exception details returned to caller — return generic messages and log details securely.
- F-04 (Medium): Debug mode enabled — disable debug in production and use safe configuration.

## Important
The vulnerable file is deliberately included to show the review and before/after remediation. It is a local educational example only. Do not deploy it or put real credentials in this project.
