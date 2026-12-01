# Starting a New Line

A line is a pair of branches: `vX.Y-dev` for integration and `vX.Y` for finals. On 0.x a minor bump is breaking, so
`0.19 → 0.20` opens a new pair instead of tagging on top of the current one

## 1. Switch and Branches

A new line becomes the active line when it is cut. `Fast-forward main` moves `main` only along the line that `main`'s
own `support/ci/ACTIVE_DEV_BRANCH` names, so the switch lands on the previous line first and the new line is cut from
it. Keep this order:

1. Promote the previous line's `.0` final first, so its release commit is on that line's dev branch below the switch
   commit. The new line derives its versions from it, see [Before the First Final](#4-before-the-first-final)
2. On the previous line's dev branch, land `ci: make vX.Y-dev the active line`, which sets
   `support/ci/ACTIVE_DEV_BRANCH` to the new `vX.Y-dev`. `main` still names the previous line, so `Fast-forward main`
   moves `main` to this commit, and from then on `main` names the new line
3. Wait until that `Fast-forward main` run is green and `main` is at the switch commit
4. Cut `vX.Y-dev` from the switch commit or a later one, right away: until it exists, PRs into `main` are retargeted to
   a missing branch. Cut from an earlier commit, `main` is not an ancestor of the new line, every forward fails with
   *main has diverged*, and linear history forbids the merge that would repair it
5. Create `vX.Y` at a commit already in `vX.Y-dev`, for example the one it was cut from. The promotion PR needs it as
   its base, and the `E2E Tests` ruleset does not apply to creating a branch
6. On `vX.Y-dev`, set the version in `pyproject.toml` to the newest final of the previous line, run `uv lock` and
   commit it as `build: report <version> until the first X.Y release`. The branch otherwise reports the RC it was cut
   at, which fails the `genlayer-py>=<final>` minimum of dependents such as genlayer-testing-suite, so E2E cannot
   install them against it. Repeat whenever the previous line ships a final until this line releases. It is the only
   hand edit of the version: the first release commit replaces it
7. Check workflows that name a branch, such as the `if:` in `.github/workflows/smoke.yml`

The previous line keeps shipping patches: pushes to its dev branch leave `main` alone, and `Branch Policy` guards the
promotion of every line, not only the active one. The lines diverge from the cut: a fix of the previous line reaches
this one only as its own PR into `vX.Y-dev`

## 2. Enroll in E2E

Add the dev branch to the matching track in genlayer-e2e `release-trains.yaml`. Until then, `/run-e2e` on its PRs
answers *Request needs attention* and the promotion PR cannot get `E2E Tests`. The line is active from its cut, so
update the release-train matrix there in the same change

## 3. First Release Candidate

```bash
support/scripts/release.sh minor --allow-major
```

gives `X.Y.0-rc.1`. From then on ask for the version itself, `X.Y.0-rc.2`, then `X.Y.0`: a keyword counts from the last
RC and would skip a version, which the script refuses

## 4. Before the First Final

The line needs at least 1 `feat` or breaking commit since the previous final; with only fixes, history keeps deriving
a version of the previous line and `X.Y.0` is refused

The release tool derives the next version from the newest final it can reach, so the previous line's `.0` final must
be in the history of `vX.Y-dev`; without it `support/scripts/release.sh X.Y.0` is refused. Its later patches are not
required. A line cut as in [1](#1-switch-and-branches) already has it. A line cut before that final records it once,
without taking its tree, before the line's first RC:

```bash
git merge -s ours --no-commit vP.Q.0
git checkout vP.Q.0 -- CHANGELOG.md
git commit -m "build: merge vP.Q.0 into vX.Y-dev"
```

Check first that the tag's changes reached the line as their own commits; `-s ours` drops anything that did not. After
an RC of this line, keep its `CHANGELOG.md` and add the `vP.Q.0` section by hand instead: the checkout would drop the RC
sections. Open a PR with this commit as its head and get `E2E Tests` green on it, then an admin pushes that commit to
`vX.Y-dev`, bypassing the linear-history ruleset. Do not merge the PR: squash or rebase drops the ancestry, and the
merge button adds a second merge commit. `--promote` rechecks against origin and, if it fails, revert the release
commit, merge, and cut it again
