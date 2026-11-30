# Assignment 07 — Security Testing and Continuous Security Validation

Read the [official Assignment 07 instructions][assignment] for scope,
requirements, and submission details. Check the course LMS for the deadline.

## Start here

| File | What to do |
|---|---|
| [report.md](report.md) | Fill in the ten numbered sections with your own observations, answers, and evidence links. |
| [evidence/](evidence/) | Save redacted screenshots or short excerpts here. Link them from the report. |
| [security_response.json](security_response.json) | Use this synthetic response for the controlled CI exercise. Restore its original content before tagging. |
| [test_security_fixture.py](test_security_fixture.py) | Run the starter checks as supplied throughout the experiment. |
| [GitHub Actions workflow](../.github/workflows/assignment-07-security-tests.yml) | Open Actions and capture the results for your three commits. |

## Work through the assignment

1. Start your own local Project VITAL/OpenEMR instance. From the team
   repository root, run the offline fixture checks:

   ```bash
   python3 -m unittest discover -s assignment-07 -p 'test_*.py' -v
   ```

   On Windows, use `py -3` if that is how you start Python 3.

2. Complete report sections 1–6. Use ordinary browser navigation to observe
   the baseline and sign-in boundary on your local instance. Use fictional
   data. Keep the OpenEMR observations separate from your offline fixture
   results.

3. Complete sections 7–9. Commit and push the intact starter to get the
   first **GREEN** run. On an experiment branch, remove only
   `X-Content-Type-Options` from your team's JSON fixture. Keep the JSON
   valid, rerun locally, then commit and push for **RED**. Restore the value
   `nosniff`, rerun, and commit and push for the final **GREEN**. Record the
   three commit IDs and Actions run links along with the failure message.
   The fixture checks read a file and make no network requests.

4. Complete section 10 and the submission checklist. Make sure the restored
   fixture and completed report are in the final commit. Tag that commit
   `assignment-07`, verify the tag on GitHub, and submit your private team
   repository URL and tag through the LMS.

[assignment]: https://github.com/CSCI3364-Fall2026/Project_VITAL/blob/main/assignments/07-security-testing/README.md
