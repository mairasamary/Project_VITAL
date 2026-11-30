# Assignment 02 — Instructor Guide

## System Architecture

Use the [released assignment][course] to help each team trace one bounded
workflow from Assignment 01 through the browser, implementation, and data
model. Appointment creation, vitals, and patient data validation were
represented in the Fall 2026 team work that carried into Assignment 03.

## Prepare the team workspace

Keep using the same private repository. The Fall 2026 teams used
`assignment-02/` for these materials, with some differences in filenames:

| Evidence area | Typical files |
|---|---|
| Workflow boundary and runtime trace | `workflow-definition.md`, `http-trace.md` |
| C4 context, container, and focused components | Diagram sources and exports under `diagrams/` or linked from an architecture summary |
| Implementation and dependencies | `source-investigation.md` and a focused dependency map |
| Data model and UI-to-storage evidence | Focused ERD and `ui-database-trace.md` |
| Testing implications and reasoning | `testing-analysis.md`, `architecture-questions.md` |
| AI verification, if used | `ai-verification-log.md` |

Ask students to use their local OpenEMR instance and the matching version of
the source. The workflow definition should name the actor, starting and
ending conditions, main steps, and important data.

## Review an evidence chain before grading

Ask each team to walk through one UI action, the relevant HTTP request,
the implementation location, and the data it reads or writes. Check
that the trace includes at least three meaningful requests and the source
investigation covers at least three relevant locations. The focused ERD
and UI-to-database trace should account for at least three pieces of data.

Read the three C4 diagrams at their intended levels. The context shows actors
and system boundaries. The container diagram shows major runtime services.
The component diagram identifies the implementation pieces that matter to the
chosen workflow. Have students distinguish observed, inferred, and unknown
relationships and preserve editable diagram sources where applicable.

## Review and grading

| Criterion | Weight | Review cue |
|---|---:|---|
| Workflow and HTTP trace | 15% | Requests connect to user actions within a clear boundary. |
| C4 context and containers | 15% | The two levels use appropriate abstractions. |
| Focused components | 15% | Relationships have implementation or runtime evidence. |
| Source investigation | 10% | Code locations explain the behavior and indicate confidence. |
| Focused ERD and UI-to-database trace | 15% | Data claims connect to relevant tables or fields. |
| Dependency map | 10% | Dependencies are relevant to the selected workflow. |
| Testing analysis | 15% | Architecture evidence improves three Assignment 01 test ideas. |
| Communication, evidence, and uncertainty | 5% | Claims are traceable and uncertain links are labeled. |

Check answers to all six architecture questions. If AI was used, check
at least two claims or suggestions against the team's evidence. Verify the
`assignment-02` tag using the [Student Submission Guide](../docs/STUDENT_SUBMISSION_GUIDE.md).
Before starting Assignment 03, have the team point out two or three
candidate units and describe the dependencies that could affect isolation.

[course]: https://github.com/CSCI3364-Fall2026/Project_VITAL/blob/main/assignments/02-system-architecture/README.md
