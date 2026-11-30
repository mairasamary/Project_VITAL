# Project VITAL Assignments

This repository contains materials for teaching and adapting Project VITAL.
For **CSCI3364 — Software Testing, Quality and Security, Fall 2026**, use the
[official student assignments](https://github.com/CSCI3364-Fall2026/Project_VITAL/tree/main/assignments)
for release instructions and the course LMS for deadlines and submissions.

## Fall 2026 releases

All seven assignments below were released in the course repository. The
local links open the corresponding materials in this instructor repository.

| Assignment | Focus | Instructor guide |
|---|---|---|
| [01 — System Exploration](01-system-exploration/README.md) | Explore OpenEMR workflows and identify testing opportunities. | [Guide](../instructor/ASSIGNMENT_01_INSTRUCTOR_GUIDE.md) |
| [02 — System Architecture](02-system-architecture/README.md) | Trace an OpenEMR workflow through its interface, implementation, and data model. | [Guide](../instructor/ASSIGNMENT_02_INSTRUCTOR_GUIDE.md) |
| [03 — Unit Testing and Continuous Integration](03-unit-testing-ci/README.md) | Design focused unit tests and validate them in CI. | [Guide](../instructor/ASSIGNMENT_03_INSTRUCTOR_GUIDE.md) |
| [04 — Data Testing: Quality, Integrity, and Scale](04-data-testing/README.md) | Validate synthetic data, integrity, atomicity, insertion order, and scale. | [Guide](../instructor/ASSIGNMENT_04_INSTRUCTOR_GUIDE.md) |
| [05 — Privacy Testing](05-privacy-testing/README.md) | Evaluate pseudonymization, re-identification risk, and privacy regression checks. | [Guide](../instructor/ASSIGNMENT_05_INSTRUCTOR_GUIDE.md) |
| [06 — Accessibility Testing](06-accessibility-testing/README.md) | Evaluate an OpenEMR workflow and test accessibility regressions in a controlled fixture. | [Guide](../instructor/ASSIGNMENT_06_INSTRUCTOR_GUIDE.md) |
| [07 — Security Testing and Continuous Security Validation](07-security-testing/README.md) | Model threats, observe local OpenEMR security controls, and test a synthetic fixture in CI. | [Guide](../instructor/ASSIGNMENT_07_INSTRUCTOR_GUIDE.md) |

Assignment 07 includes the [starter files](07-security-testing/starter) and
[team templates](07-security-testing/templates). Teams 01, 02, and 03 received
the same starter, and each initial workflow passed. See the instructor guide
for the file mapping and grading checks.

The [Student Setup Guide](../docs/STUDENT_SETUP.md) covers local OpenEMR.
The [Student Submission Guide](../docs/STUDENT_SUBMISSION_GUIDE.md) covers
private team repositories, submission tags, and the LMS.

## Planned Modules

1. System Understanding
   - C4 model
   - URL/workflow flow map
   - ERD / ORM relationships
   - module/package dependency graph

2. Unit Testing

3. Integration Testing

4. System Testing

5. Continuous Testing

6. Accessibility Testing
   - WCAG
   - automated and manual checks

7. Data Testing
   - anonymization
   - synthetic-data generation
   - atomicity
   - insertion order
   - reproducibility
   - small / medium / high data volumes

8. Security Testing
   - controlled SQL injection testing
   - availability/load-related testing in isolated environments

9. Acceptance Testing
   - stakeholder use cases
   - acceptance criteria
   - end-to-end validation

Assignments should be designed so instructors may use the entire sequence or adopt individual modules independently.
