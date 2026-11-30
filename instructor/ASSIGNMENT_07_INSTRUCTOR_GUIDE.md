# Assignment 07 — Instructor Guide

Assignment 07 uses local OpenEMR for browser observations and an offline JSON
fixture for continuous validation. Grade those two sources of evidence
separately.

- [Released student instructions][course]
- [Instructor copy of the instructions and starter files](../assignments/07-security-testing/README.md)
- [Student Setup Guide](../docs/STUDENT_SETUP.md)
- [Student Submission Guide](../docs/STUDENT_SUBMISSION_GUIDE.md)

## Release and distribution

The Fall 2026 course repository released Assignment 07 in commit
[`fb9dcbf`][release]. The due date and submission slot are managed in the
course LMS.

Teams 01, 02, and 03 received identical assignment files and workflow
contents on their private repositories' main branches. Each initial workflow
passed. Check each team's Actions tab for the instructor-provided starting
run. Students should collect and explain their own three workflow runs.

To provision another private team repository, use the following mapping.
Check for existing student files before adding the starter.

| Source in this repository | Destination in the team repository |
|---|---|
| [templates/team-readme.md][teamreadme] | `assignment-07/README.md` |
| [templates/report.md][report] | `assignment-07/report.md` |
| [templates/evidence/README.md][evidence] | `assignment-07/evidence/README.md` |
| [starter/security_response.json][fixture] | `assignment-07/security_response.json` |
| [starter/test_security_fixture.py][tests] | `assignment-07/test_security_fixture.py` |
| [starter/security-tests.yml][workflow] | `.github/workflows/assignment-07-security-tests.yml` |

## Instructor validation

1. Open the local OpenEMR entry point in a signed-out browser. Confirm
   students can reach sign-in and observe the initial navigation in the
   browser's Network panel. Record the scheme and OpenEMR version. The
   visible headers and cookie attributes can vary with configuration and
   protocol. Accept **not observed** when students explain why.
2. Run the bundled checks from the instructor repository root:

   ```bash
   python3 -m unittest discover -s assignments/07-security-testing/starter -p 'test_*.py' -v
   ```

   The intact fixture should pass all four checks. In a disposable copy,
   remove only the `X-Content-Type-Options` entry. Exactly one assertion
   should fail, and restoring `nosniff` should return all four checks to
   passing. The checks read a local file and require no running server.
3. Confirm the team workflow is enabled. For the student experiment, require
   three workflow links and their commit IDs. The RED run should fail on
   the intended assertion. Check that the final tag points to a commit
   with the restored fixture.

## Review and grading

| Evidence | What to look for |
|---|---|
| Scope and threat model | Assets, actors, entry points, trust boundaries, and at least three threats tied to Patient Finder. |
| Live OpenEMR observations | The reported page, status, redirect, and properties correspond to the documented browser session. Screenshots omit credentials and session identifiers. |
| Sign-in and role reasoning | Conclusions are limited to the observed entry point. At least one proposed test addresses role permissions. |
| Local checks and CI | The student explains the expected failure, supplies all three run links, and restores the fixture before tagging. |
| Strategy and submission | Answers cover Questions 1–10, distinguish live observations from fixture checks, and include the private repository URL and `assignment-07` tag. |

A passing fixture workflow shows that the supplied assertions accept the
synthetic response. Evaluate OpenEMR observations and role-test designs using
their own evidence. Use fictional records and ordinary local navigation
throughout the released exercise.

[course]: https://github.com/CSCI3364-Fall2026/Project_VITAL/blob/main/assignments/07-security-testing/README.md
[release]: https://github.com/CSCI3364-Fall2026/Project_VITAL/commit/fb9dcbf
[teamreadme]: ../assignments/07-security-testing/templates/team-readme.md
[report]: ../assignments/07-security-testing/templates/report.md
[evidence]: ../assignments/07-security-testing/templates/evidence/README.md
[fixture]: ../assignments/07-security-testing/starter/security_response.json
[tests]: ../assignments/07-security-testing/starter/test_security_fixture.py
[workflow]: ../assignments/07-security-testing/starter/security-tests.yml
