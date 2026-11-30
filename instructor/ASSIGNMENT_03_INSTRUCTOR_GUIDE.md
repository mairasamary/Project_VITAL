# Assignment 03 — Instructor Guide

## Unit Testing and Continuous Integration

The [released assignment][course] builds on Assignment 02. Each team
selects and justifies a small unit from its workflow, designs tests, and
uses the same isolation strategy for local PHPUnit and GitHub Actions.

## Provision and validate the starter

Use the [unit-testing environment guide](../environment/unit-testing/README.md)
and [instructor validation checklist](../environment/unit-testing/INSTRUCTOR_VALIDATION.md).
The Fall 2026 team workflow used PHP 8.2, the OpenEMR ref `v8_2_0`, and
`phpunit-isolated.xml`. Verify the semester versions before repeating the
release. Keep the OpenEMR checkout under `.project-vital/` as a local cache.

From a validation checkout, with Docker running:

```bash
bash environment/unit-testing/setup-unit-tests.sh
mkdir -p assignment-03/tests
cp environment/unit-testing/examples/ProjectVITALSmokeTest.php assignment-03/tests/
bash environment/unit-testing/run-unit-tests.sh
```

The supplied smoke test should report two tests and two assertions. It
checks setup and does not count toward the team's six meaningful tests.
Use the [workflow template](../environment/unit-testing/github-actions-unit-tests.template.yml)
at `.github/workflows/unit-tests.yml` in each private team repository.

Fall 2026 team folders included `unit-selection.md`,
`testability-assessment.md`, `existing-tests-analysis.md`, `test-design.md`,
`failure-analysis.md`, `unit-testing-limits.md`, test files under
`assignment-03/tests/`, and local or CI evidence. Coverage and AI verification
were recorded in separate files where applicable.

## Teaching and CI checkpoints

1. Review two or three candidates traced to Assignment 02. Look for a unit
   with defined inputs, outputs, and dependencies that can be isolated.
2. Review two existing OpenEMR isolated tests and the team's test-design
   table before implementation. Look for at least six distinct cases,
   including normal, boundary, invalid or error, and risk-based behavior.
   Verify at least one data-driven or parameterized test.
3. Check that PHPUnit ran the team's tests locally. For the controlled
   **GREEN → RED → GREEN** exercise, have the team temporarily change one
   expected result in its own test, explain the assertion failure, and
   restore the correct expectation. Collect the result locally and in CI.
4. Review the actual PHPUnit job and, when present, the JUnit and Clover
   artifacts. A successful workflow can indicate that the test step was
   skipped when no test files were found. Check that PHPUnit ran and that
   evidence includes the team's tests beyond the smoke test.

## Review and grading

| Criterion | Weight | Review cue |
|---|---:|---|
| A2 linkage and testability | 15% | The unit is grounded in the earlier workflow and its dependencies are understood. |
| Test design | 20% | Cases are justified and expected behavior has a source. |
| Implementation | 20% | At least six meaningful tests pass with useful assertions. |
| Parameterization and coverage | 10% | The data set adds cases and coverage is interpreted within its limits, when supported. |
| Continuous integration | 20% | The workflow runs the pinned isolated suite and the team can explain it. |
| Failure and restoration evidence | 10% | The intended assertion failed locally and in CI, then passed again. |
| Reflection and communication | 5% | The report explains what needs integration, system, or acceptance testing. |

If AI was used, check at least two evaluated suggestions and look for one
entry that shows judgment about whether to accept, revise, or reject it.
Before grading, verify that the `assignment-03` tag points to the restored
green submission and that no local caches or secrets were committed.
See the [Student Submission Guide](../docs/STUDENT_SUBMISSION_GUIDE.md).

[course]: https://github.com/CSCI3364-Fall2026/Project_VITAL/blob/main/assignments/03-unit-testing-ci/README.md
