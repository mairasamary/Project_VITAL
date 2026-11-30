# Instructor validation gate

Run from the project root:

```bash
bash environment/security-testing/run_stage1_validation.sh
```

Expected: all fixture assertions pass. In a disposable copy of the fixture only, remove the nosniff header, rerun and confirm the named assertion fails; restore and rerun. Never modify OpenEMR for this experiment.

For live validation, configure three approved local test roles and synthetic records. Record the actual OpenEMR version, role permissions, local URL and workflow selectors (never credentials). Verify a positive authorized control, negative restricted-role control, logout behavior and a fourth relevant property. Use separate browser contexts. Confirm expected identity and protected content, not merely status codes. Record failures as findings rather than changing assertions. Do not release reference results as verified until these checks have actually run.
