# workflow-gates-pilot

A **public sandbox** for testing whether GitHub's built-in workflow gates do what we expect, without any business code or secrets:

- `.github/ISSUE_TEMPLATE/`: task / decision / incident forms
- `.github/pull_request_template.md`
- `GATE-TIERS.md`: tier-1 / tier-2 / tier-3 gate rules
- `scripts/validate_issue_forms.py`: local Issue Forms validation

## Why public
On a GitHub Free account, branch protection / rulesets are unavailable for private repositories. This sandbox exists only to test the mechanics (required status check, PR-only merge, conversation resolution, linear history). It contains templates and docs only.

## How validation works in this pilot
1. Run `python scripts/validate_issue_forms.py` (requires PyYAML).
2. Post the `validate-issue-forms` commit status on the PR head via GitHub API.
3. GitHub branch protection requires this status; without it, merge is blocked.

Full automation with GitHub Actions is pending a GitHub token with `workflow` scope.
