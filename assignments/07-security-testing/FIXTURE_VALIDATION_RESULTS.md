# Local fixture validation

Source: instructor-supplied terminal output, Python 3.11.3.

| Stage | Observed result |
|---|---|
| Baseline | Syntax validation and all eight assertions passed |
| Controlled regression | Root returned 200; X-Content-Type-Options is nosniff assertion failed as expected |
| Restoration | All eight assertions passed; git status --short produced no listed changes |

The instructor removed only the nosniff header from the synthetic fixture and restored it with git restore. No OpenEMR changes were involved. This validates the local fixture experiment, not remote GitHub Actions or live OpenEMR security.
