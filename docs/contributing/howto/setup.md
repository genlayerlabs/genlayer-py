# Setup

## Prerequisites

1. Python 3.12 or newer
2. [uv](https://docs.astral.sh/uv/)

## Dev Environment

```bash
git clone https://github.com/genlayerlabs/genlayer-py.git
cd genlayer-py
uv sync --group dev
```

`uv sync` creates `.venv/` from `uv.lock`; run tools through `uv run`. After changing dependencies in `pyproject.toml`,
run `uv lock` and commit `uv.lock`: CI runs `uv lock --check`

## Dependencies

1. A runtime dependency in `[project] dependencies` takes only a lower bound, `web3>=7.10.0`: users install the SDK
   next to their own pins, and `==` or `~=` makes it unresolvable for them. Exact versions belong in `uv.lock`
2. Raise the lower bound in the same PR that starts using an API newer than it, then `uv lock`. CI installs what `uv.lock`
   pins, never the bound itself, so nothing catches a bound left too low
3. Tools in the `dev` group are pinned with `==`, so local hooks and CI run the same version

## Git Hooks

```bash
uv run pre-commit install
```

`.pre-commit-config.yaml` formats Python with Black, lints it with Ruff, type checks `genlayer_py/`, `tests/` and
`support/` with Pyright, checks local Markdown links and checks commit messages, see [committing.md](committing.md).
`uv run pre-commit run --all-files` runs them on the whole tree, as CI does, with the `pre-commit` version from `uv.lock`

Ruff and Pyright read their settings from `pyproject.toml`. Pyright runs from `.venv/`, so run `uv sync --group dev`
first. Silence a diagnostic only when the upstream type is wrong, with `# pyright: ignore[<rule>]` and the reason

## Building

`uv build` writes the sdist and wheel to `dist/`, as `publish.yml` does

## Using a Local Checkout From Another Project

```bash
pip install -e path/to/genlayer-py --config-settings editable_mode=strict
```

An editable install picks up source changes without reinstalling; reinstall only after changing project metadata. In a
uv project use `uv add --editable path/to/genlayer-py` instead
