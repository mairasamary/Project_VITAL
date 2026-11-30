# Assignment 7 — Security Testing and Continuous Security Validation

For distribution, validation, and grading, see the
[Assignment 07 Instructor Guide](../../instructor/ASSIGNMENT_07_INSTRUCTOR_GUIDE.md).

**CSCI3364 — Software Testing, Quality and Security | Team assignment**

## Purpose

Use the Patient Finder workflow to practice collecting security evidence in
Project VITAL. You will model threats, observe the behavior of your local
OpenEMR instance, and verify that continuous integration detects a change to
a synthetic security fixture.

Follow the [Student Setup Guide](../../docs/STUDENT_SETUP.md) before starting.
Use your own local course instance and fictional data. The activities below
use ordinary browser navigation and offline checks against course-provided
files. Keep screenshots free of passwords, session identifiers, and patient
information. Ask your instructor if the scope of an activity is unclear.

## 1. Set up and validate the starter

1. Start the local OpenEMR instance and confirm its login page opens.
2. In your private team repository, create `assignment-07/` and copy the
   [synthetic response fixture](starter/security_response.json) and
   [Python checks](starter/test_security_fixture.py) into it.
3. From the team repository root, run the following with Python 3. Use
   `py -3` in place of `python3` on Windows if needed.

   ```bash
   python3 -m unittest discover -s assignment-07 -p 'test_*.py' -v
   ```

Record the result and the Python version. **Question 1.** Why validate a
check against controlled inputs before using its results to assess an
application?

## 2. Define the scope and model threats

Use the Patient Finder or patient lookup workflow. Draw or describe the path
from the browser through OpenEMR to stored patient records. Identify the
assets, actors, entry points, and trust boundaries. Describe at least three
threats, one property you can check within the exercise, and one concern
that needs a different assessment.

**Question 2.** How does the scope affect which evidence you can collect and
which conclusions you can make?

## 3. Observe your local OpenEMR baseline

Open your browser's Network panel, then navigate normally to the local
OpenEMR address from the setup guide. Inspect the first document request and
its login redirect, if present. Use your local HTTPS address for the HTTPS
observations if it is already configured and trusted. Record the scheme you used.

| Property | What to record |
|---|---|
| HTTP status and redirects | The status codes and the final page |
| Strict-Transport-Security | Present, absent, or unavailable on the observed response |
| Content-Security-Policy | Present, absent, or unavailable |
| X-Content-Type-Options | Present, absent, or unavailable |
| Referrer-Policy | Present, absent, or unavailable |
| Frame protection | Any observed frame-related policy |
| Session cookie attributes | Whether Secure, HttpOnly, and SameSite were visible |

Use status and attribute names as evidence. Do not copy cookie values, query
tokens, or unredacted network exports. Mark anything you could not inspect as
**not observed**. **Question 3.** Pick two observations. Explain what each
control is intended to do and the limits of what you observed.

## 4. Check the sign-in boundary

In a private browser window with no OpenEMR session, enter your local OpenEMR
home address. Record whether the browser reaches sign-in and whether the
patient workspace appears before sign-in. Keep the evidence focused on the
page title or login form.

**Question 4.** What does this tell you about the entry point? What additional
role checks would you need to assess the Patient Finder workflow?

## 5. Design two threat-driven checks

Choose two threats from your model. At least one should concern role
permissions. For each, record the security property, preconditions, expected
behavior, evidence to collect, and possible false positives or negatives.
Use examples such as checking which menus appear for two test roles or
verifying that sign-out returns the browser to sign-in. You may document
other concerns at the design level.

**Question 5.** Which proposed check would provide stronger evidence, and why?

## 6. Explain the fixture and its limits

Read the provided JSON and tests. The JSON represents an example response from
a fictional application. The checks assert an expected sign-in redirect,
selected response headers, and cookie attributes. They read a file and do
not connect to a server.

**Question 6.** Why is a repeatable fixture useful in CI? Which claims about
the live OpenEMR application would still require separate evidence?

## 7. Capture the first GREEN run

1. Copy the [workflow template](starter/security-tests.yml) to
   `.github/workflows/assignment-07-security-tests.yml` in your private team
   repository.
2. Commit and push the intact fixture, test file, and workflow to your team
   branch. Open **Actions → Project VITAL Security Tests** and confirm the
   run passed.
3. Record the commit ID, workflow run link, and test result.

## 8. Capture a controlled RED run

Create an experiment branch from the passing commit. In your team's copy of
`assignment-07/security_response.json`, remove only the
`X-Content-Type-Options` entry. Keep the JSON valid and leave the test file
unchanged. Rerun locally and confirm the failure identifies the missing
header. Commit and push the experiment on that branch and capture the failed
workflow and commit ID.

**Question 7.** Why is a failure tied to the missing fixture property stronger
evidence than an unrelated syntax error?

## 9. Restore GREEN

Restore the removed header to its original value, `nosniff`. Rerun locally,
commit and push, then verify the next workflow passes. Record the final
commit ID and link. Keep the restored files in your final tagged submission.

**Question 8.** What does the GREEN → RED → GREEN sequence demonstrate about
the check? Which application behaviors does it leave untested?

## 10. Propose a security testing strategy

Write a short strategy covering passive configuration review, role and
sign-in checks, offline fixture regression tests, and manual threat analysis.
For each, state when it should run, who reviews it, what evidence to retain,
and what the method can establish.

**Question 9.** Which checks should run on each commit and which belong in
manual or pre-release review? Explain why. **Question 10.** How would you
describe a passing CI run to a stakeholder without overstating its coverage?

## Deliverables and submission

In your private team repository under `assignment-07/`, include:

- A Markdown or PDF report with answers to Questions 1–10, scope, the threat
  model, the observation table, both proposed checks, and your strategy.
- Redacted evidence for local setup, the baseline, the sign-in boundary, and
  the local fixture results.
- The restored fixture and test file, with the workflow in
  `.github/workflows/`. Include commit IDs and Actions links for each of the
  three GREEN → RED → GREEN runs.

Follow the [Student Submission Guide](../../docs/STUDENT_SUBMISSION_GUIDE.md).
Tag the final team commit `assignment-07`, verify the tag on GitHub, and
submit your private team repository URL and tag in the course LMS. Use the
LMS for the deadline.
