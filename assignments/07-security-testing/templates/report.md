# Assignment 07 — Team Report

- **Team** [name]
- **Team members** [names]
- **Date** [date]

Replace each bracketed prompt with your team's findings. Link the evidence
you collected and identify anything you could not observe.

## 1. Local setup and starter validation

- OpenEMR version and local scheme: [record]
- Python version: [record]
- Fixture command and result: [record]
- Evidence: [link]

**Q1.** Why validate a check against controlled inputs first? [answer]

## 2. Scope and threat model

- Workflow and data flow: [describe or link a diagram]
- Assets and actors: [list]
- Entry points and trust boundaries: [list]
- One property in scope: [describe]
- One concern that needs a different assessment: [describe]

| Threat | Asset at risk | Trust boundary or precondition | Possible impact |
|---|---|---|---|
| [Threat 1] | | | |
| [Threat 2] | | | |
| [Threat 3] | | | |

**Q2.** How does scope limit your evidence and conclusions? [answer]

## 3. Local OpenEMR baseline

| Property | Observed result | Response or evidence reference |
|---|---|---|
| Status codes, redirects, and final page | | |
| Strict-Transport-Security | | |
| Content-Security-Policy | | |
| X-Content-Type-Options | | |
| Referrer-Policy | | |
| Frame protection | | |
| Session cookie Secure | | |
| Session cookie HttpOnly | | |
| Session cookie SameSite | | |

Use **not observed** when you could not inspect a property. Record attribute
names and presence without including cookie values or query tokens.

**Q3.** Explain the purpose and limits of two observed controls. [answer]

## 4. Sign-in boundary

- Starting state and action: [record your signed-out browser navigation]
- Expected result: [record]
- Actual result and whether the patient workspace appeared: [record]
- Evidence: [link]

**Q4.** What does the entry-point result show, and which role checks would
you still need for Patient Finder? [answer]

## 5. Two threat-driven checks

At least one design should cover role permissions.

| Detail | Check 1 | Check 2 |
|---|---|---|
| Threat and security property | | |
| Preconditions and permitted action | | |
| Expected behavior | | |
| Evidence to collect | | |
| Possible false positive or false negative | | |

**Q5.** Which proposed check provides stronger evidence, and why? [answer]

## 6. Fixture behavior and limits

- Properties checked by the fixture tests: [list]
- Behaviors outside fixture coverage: [list]

**Q6.** Why use a repeatable fixture in CI, and what would require separate
OpenEMR evidence? [answer]

## 7. First GREEN run

| Commit ID | GitHub Actions run link | Local result and evidence |
|---|---|---|
| | | |

## 8. Controlled RED run

| Commit ID | GitHub Actions run link | Failing check and evidence |
|---|---|---|
| | | |

**Q7.** Why is this assertion failure stronger evidence than a syntax error?
[answer]

## 9. Restored GREEN run

| Commit ID | GitHub Actions run link | Restored property and evidence |
|---|---|---|
| | | |

**Q8.** What does GREEN → RED → GREEN demonstrate, and what remains untested?
[answer]

## 10. Security testing strategy

| Method | When it runs | Who reviews | Evidence to retain | What it can establish |
|---|---|---|---|---|
| Passive configuration review | | | | |
| Role and sign-in checks | | | | |
| Offline fixture regression tests | | | | |
| Manual threat analysis | | | | |

**Q9.** Which checks belong on each commit and which require manual or
pre-release review? [answer]

**Q10.** How would you describe a passing CI run to a stakeholder? [answer]

## Submission checklist

- [ ] We answered Questions 1–10 and linked the local evidence.
- [ ] We recorded commit IDs and Actions run links for GREEN, RED, and GREEN.
- [ ] The final commit contains the restored fixture, checks, and workflow.
- [ ] We verified the `assignment-07` tag on GitHub and submitted the private
      repository URL and tag through the LMS.
