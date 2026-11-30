# Assignment 01 — Instructor Guide

## System Exploration

Students work in teams to explore OpenEMR from a user's perspective. Their
observations, risks, and candidate tests become the starting point for
Assignment 02. Use the [released assignment][course] for requirements and
the LMS for the deadline.

## Prepare the team workspace

Confirm students can start their own local OpenEMR instance using the
[Student Setup Guide](../docs/STUDENT_SETUP.md), sign in, and reach the
patient search and calendar. Give each team a private repository with
`assignment-01/`. The Fall 2026 team workspaces used these files:

| File | What to collect |
|---|---|
| `exploration-log.md` | Meaningful results across the guided tasks. |
| `exploration-challenges.md` | Attempt, result, and interpretation for each of the three challenges. |
| `network-observation.md` | One UI action, HTTP method, endpoint, status, and interpretation. |
| `testing-opportunities.md` | At least eight observations tied to risks and candidate tests. |
| `feature-map.md` | A one-page map of user-visible functions and relationships. |
| `reflection.md` | A 250–400 word team reflection. |
| `evidence/` | Five to eight labeled screenshots using fictional data. |

Ask students to create at least three fictional patients and document
evidence from registration, search, editing, appointment scheduling,
clinical encounter and history tasks, and persistence after signing out and
back in. Use the published list for the complete guided exercise.

## Classroom checkpoint

Have each team show a saved fictional record, one search that locates it,
and one Network-panel observation from a save. Ask what the displayed result
proves and which conclusions still need another test.

In the clean-start pilot, the fresh calendar returned no openings until
an **In Office** block was added for the synthetic provider calendar.
**Find Available** then returned a bookable slot. A future-dated appointment
saved as **Arrived** while the encounter selector stayed empty. If students
hit those conditions, have them record scheduling, status, and encounter
creation as separate observations. The published assignment asks them to
create an encounter.

## Review and grading

| Criterion | Weight | Review cue |
|---|---:|---|
| Guided workflow completion | 25% | Evidence shows meaningful interaction with the required workflows. |
| Exploration log | 20% | Observations describe what happened and what remains uncertain. |
| Testing opportunities | 20% | Each idea connects an observation, a risk, and a test. |
| Challenges and network observation | 15% | Results are interpreted objectively and a request is tied to a visible action. |
| Feature map | 10% | The map reflects functional areas students actually explored. |
| Evidence and reflection | 10% | Screenshots support claims and the reflection explains risk priorities. |

Look for labeled evidence with no credentials, session tokens, or real
patient details. Verify the `assignment-01` tag and repository reference
using the [Student Submission Guide](../docs/STUDENT_SUBMISSION_GUIDE.md).
Ask the team to identify a well-evidenced workflow to carry forward.

[course]: https://github.com/CSCI3364-Fall2026/Project_VITAL/blob/main/assignments/01-system-exploration/README.md
