# Pull Requests

## Target Branch

| Change | Base |
|---|---|
| Fix or feature for the current line | `vX.Y-dev` named in `support/ci/ACTIVE_DEV_BRANCH` on `main` |
| Breaking change, or work for the next line | the next `vX.Y-dev`, if it exists |
| Fix for an older line | that line's `vX.Y-dev`; port it forward in a separate PR |

1. A PR opened against `main` is retargeted to the active dev branch by `Retarget main PRs`
2. Only the promotion PR targets a stable branch, see [release.md](releasing/release.md). `Branch Policy` enforces it
   for every line: it fails a PR into `vX.Y` whose head is not `vX.Y-dev`

## Checks

| Check | Gate | Trigger |
|---|---|---|
| `validate-end` | required, the only one | every push to the PR, and a title or base edit |
| `Smoke Tests` | advisory, may fail on testnet capacity | every push, unless the base skips it, see [testing.md](testing.md#smoke) |
| `E2E Tests` | advisory on a dev branch, required to promote | a `/run-e2e` comment by a member or collaborator |

`validate-end` closes the `Tests` workflow and passes only when all of its jobs pass: unit tests, pre-commit, branch
policy, and commit messages, which checks every commit message, the PR title, the subject of a squash merge, and the
body against `.github/pr-lint.toml`

`E2E Tests` runs the PR against the full stack from [genlayer-e2e](https://github.com/genlayerlabs/genlayer-e2e). Only
branches listed in its `release-trains.yaml` are enrolled; a PR into another branch gets *Request needs attention*.
Comment a plain `/run-e2e`; `/run-e2e all` is not needed and costs the shared runner budget

### Changes in Other Repositories

A PR that needs an unmerged change in another GenLayer repository names it in its body, 1 line per PR, and E2E tests
them together:

```text
Depends-On: genlayerlabs/genlayer-testing-suite#123
```

### When E2E Fails

The App's comment links the run, whose plan lists the version of every component. Components this PR does not change
come from the release-train matrix in genlayer-e2e, which moves on its own: a run can turn red with no change here

| Symptom | Cause | Fix |
|---|---|---|
| *Request needs attention* | The base branch is not enrolled | Enroll it, see [new-line.md](releasing/new-line.md#2-enroll-in-e2e) |
| A dependent does not install: `genlayer-py>=X.Y.Z` is not satisfied | The matrix moved to a dependent that needs a newer SDK than the branch reports | Raise the reported version, see [new-line.md](releasing/new-line.md#1-switch-and-branches) |
| A test fails | A break here, or a component changed its contract | Fix it here, or in that component with `Depends-On` |
| Provisioning, image pull or runner errors | E2E infrastructure | Report it in genlayer-e2e; comment `/run-e2e` again once it is fixed there |

Each new `/run-e2e` cancels the run in progress on the PR

## Description

1. Title is a conventional commit, see [committing.md](committing.md)
2. Body says why, what changed for SDK users, and how it was tested
3. Name a genlayer-js counterpart PR when the change has one, or say why there is none
4. Link the issue, if any
5. A `## Delivery Context` section, when present, holds 1 `Depends-On: <ref>` or `Closes <TEAM>-<n>` per line, and
   every `##` heading is in Title Case

## Landing

A maintainer lands a PR once it is [review-ready](review-ready.md), approved and green. The base is fast-forwarded to
the PR head, which GitHub marks as merged:

```bash
git push origin <head-sha>:refs/heads/vX.Y-dev
```

Never land with a merge commit: neither the merge button, GitHub auto-merge, nor the E2E App's `/merge` or
`/merge-train`. A merge commit is a commit no check ran on. Rebase the PR on its base first if it is behind
