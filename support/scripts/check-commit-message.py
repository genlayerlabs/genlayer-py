#!/usr/bin/env python3

import argparse
import re
import subprocess
import sys
import unicodedata
from dataclasses import dataclass

VALID_TYPES = r"feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert"
COMMIT_FORMAT_RE = re.compile(rf"^({VALID_TYPES})(\([\w./,-]+\))?!?: .+$")
# Subjects git writes itself: local merges and reverts in the release flow, autosquash
GIT_GENERATED_RE = re.compile(r'^(Merge |Revert "|(fixup|squash|amend)! )')
SCISSORS_RE = re.compile(r"^# -+ >8 -+$", re.MULTILINE)
_AI_NAMES = r"(claude|gpt|chatgpt|copilot|codex|gemini|cursor|\bai\b)"

AI_PATTERNS = [
    re.compile(p, re.IGNORECASE)
    for p in [
        r"Co-Authored-By:.*claude",
        r"Co-Authored-By:.*gpt",
        r"Co-Authored-By:.*copilot",
        r"Co-Authored-By:.*anthropic",
        r"Co-Authored-By:.*openai",
        r"Co-Authored-By:.*\bai\b",
        r"Co-Authored-By:.*noreply@anthropic",
        rf"(generated|created|written) (by|with) {_AI_NAMES}",
        r"claude[\s-]code",
        r"Claude-Session:\s*https?://",
    ]
]

TICKET_PATTERNS = [
    re.compile(p, re.IGNORECASE)
    for p in [
        r"fixes #\d+",
        r"closes #\d+",
        r"resolves #\d+",
        r"part of [A-Z]+-\d+",
        r"related to [A-Z]+-\d+",
        r"fixes [A-Z]+-\d+",
    ]
]

SUBJECT_LEN_SUGGESTED = 72
SUBJECT_LEN_MAX = 120
TRAILING_EMOJI_MAX = 3

BODY_MIN_WORDS = 3
BODY_MIN_CHARS = 20

# Matches git trailer lines: "Token: value" (Co-authored-by:, Signed-off-by:, etc.)
GIT_TRAILER_RE = re.compile(r"^[A-Za-z][A-Za-z0-9-]*:\s*.+$")

# A trailing PR reference, bare (`(#42)`) or repo-qualified
# (`(genlayerlabs/genlayer-py#42)`); unstripped, it reads as emoji mid-subject
PR_REF_RE = re.compile(r"\s*\((?:[\w.-]+/[\w.-]+)?#\d+\)\s*$")
SQUASH_BULLET_RE = re.compile(r"^\*\s*")


_EMOJI_MODIFIERS = frozenset([0xFE0F, 0xFE0E, 0x200D, 0x20E3])


def _is_emoji_char(ch: str) -> bool:
    cp = ord(ch)
    if cp in _EMOJI_MODIFIERS:
        return True
    cat = unicodedata.category(ch)
    # `Sm` would take arrows and relations such as → and ≤
    if cat == "So" and cp > 0x2000:
        return True
    if 0x1F300 <= cp <= 0x1FAFF:
        return True
    return 0x2600 <= cp <= 0x27BF


def _split_trailing_emojis(text: str) -> tuple[str, str]:
    """Return (prefix, suffix) where suffix is trailing spaces+emojis."""
    i = len(text)
    while i > 0 and (text[i - 1] == " " or _is_emoji_char(text[i - 1])):
        i -= 1
    return text[:i], text[i:]


def _count_emojis(text: str) -> int:
    return sum(
        1 for ch in text if _is_emoji_char(ch) and ord(ch) not in _EMOJI_MODIFIERS
    )


def _body_without_trailers(body: str) -> str:
    """Strip git trailer lines from body text, return the remaining content."""
    lines = [
        line for line in body.splitlines() if not GIT_TRAILER_RE.match(line.strip())
    ]
    return "\n".join(lines).strip()


def _first_match(patterns: list[re.Pattern], text: str) -> str | None:
    for pat in patterns:
        m = pat.search(text)
        if m:
            return m.group()
    return None


@dataclass
class CommitPart:
    title: str
    body: str = ""
    bullet: bool = False


def parse_commit(message: str) -> list[CommitPart]:
    """
    Split a commit message into parts to validate independently.

    A squash carries a bullet per collapsed commit, each its own subject and
    body; the umbrella takes what precedes the first bullet.

    A `*` line is a bullet, full stop -- that is what lets squashing a squash
    flatten rather than nest -- so one that is not a conventional subject is a
    malformed bullet, not body text.
    """
    lines = message.splitlines()
    title = lines[0] if lines else ""
    body_lines = lines[1:] if len(lines) > 1 else []

    parts = [CommitPart(title=title)]
    bodies: list[list[str]] = [[]]

    for line in body_lines:
        stripped = line.strip()
        if not stripped:
            continue
        m = SQUASH_BULLET_RE.match(stripped)
        if m:
            bullet = stripped[m.end() :]
            parts.append(CommitPart(title=bullet, bullet=True))
            bodies.append([])
        else:
            bodies[-1].append(line)

    for part, body in zip(parts, bodies, strict=True):
        part.body = "\n".join(body).strip()
    return parts


def _check_subject(subject: str, errors: list[str], warnings: list[str]) -> None:
    clean, suffix = _split_trailing_emojis(PR_REF_RE.sub("", subject))

    if not COMMIT_FORMAT_RE.match(clean):
        errors.append("Invalid format. Expected: <type>(<scope>): <subject> [emoji…]")
        errors.append(f"  Got: '{subject}'")
        errors.append(f'  Valid types: {VALID_TYPES.replace("|", ", ")}')

    if _count_emojis(clean) > 0:
        errors.append(
            f"Emojis must only appear at the end of the subject line: '{subject}'"
        )

    n = _count_emojis(suffix)
    if n > TRAILING_EMOJI_MAX:
        errors.append(f"Too many trailing emojis ({n}). Max {TRAILING_EMOJI_MAX}.")

    length = len(subject)
    if length > SUBJECT_LEN_MAX:
        errors.append(
            f"Subject too long ({length} chars). Maximum: {SUBJECT_LEN_MAX} chars"
        )
    elif length > SUBJECT_LEN_SUGGESTED:
        warnings.append(
            f"Subject exceeds {SUBJECT_LEN_SUGGESTED} chars ({length} chars). Consider shortening."
        )


def validate_part(part: CommitPart) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    _check_subject(part.title, errors, warnings)
    if errors and part.bullet:
        errors.append(
            "  A body line starting with `*` is a squash bullet, so it must be a "
            "conventional commit subject."
        )

    if hit := _first_match(AI_PATTERNS, part.title + "\n" + part.body):
        errors.append(f"AI attribution detected: '{hit}'.")
        errors.append(
            "  Commits must not contain AI tool references or Co-Authored-By with AI names."
        )

    real_body = _body_without_trailers(part.body)
    if real_body:
        words = len(real_body.split())
        chars = len(real_body)
        if words < BODY_MIN_WORDS or chars < BODY_MIN_CHARS:
            warnings.append(
                f"Commit body is very short ({words} word(s), {chars} char(s)). Are you sure you need a body?"
            )

    if _count_emojis(part.body) > 0:
        errors.append("Emojis in the commit body are not allowed.")

    if hit := _first_match(TICKET_PATTERNS, part.body):
        warnings.append(
            f"Ticket reference in commit body ('{hit}'). Move to PR description instead."
        )

    return errors, warnings


def _check_control_chars(message: str, errors: list[str]) -> None:
    """
    Reject control characters: a message is text, newlines and tabs.

    Anything else is invisible where the message is written and meaningful to
    something downstream that reads it.
    """
    for index, char in enumerate(message):
        # `Cc` alone: emoji sequences are joined with `Cf`.
        if char in "\n\t" or unicodedata.category(char) != "Cc":
            continue
        errors.append(
            f"Control character {char!r} at offset {index}; a commit message is "
            f"text, newlines and tabs."
        )


def strip_git_comments(message: str) -> str:
    """Drop what git strips after `commit-msg` runs: `#` lines and the `-v` diff"""
    if m := SCISSORS_RE.search(message):
        message = message[: m.start()]
    return "\n".join(
        line for line in message.splitlines() if not line.startswith("#")
    ).strip()


def validate(message: str) -> tuple[list[str], list[str]]:
    all_errors: list[str] = []
    all_warnings: list[str] = []
    if GIT_GENERATED_RE.match(message):
        return all_errors, all_warnings
    _check_control_chars(message, all_errors)
    for part in parse_commit(message):
        errors, warnings = validate_part(part)
        all_errors.extend(errors)
        all_warnings.extend(warnings)
    return all_errors, all_warnings


def report(label: str, message: str) -> bool:
    errors, warnings = validate(message)

    if warnings:
        print(f"{label}: warnings ({len(warnings)}):")
        for w in warnings:
            print(f"  {w}")

    if errors:
        print(f"\n{label}: errors ({len(errors)}):")
        for e in errors:
            print(f"  {e}")
        print()
        print("Commit message rules:")
        print("  - Format: <type>(<scope>): <subject>")
        print(f'  - Types: {VALID_TYPES.replace("|", ", ")}')
        print(
            f"  - Title: <={SUBJECT_LEN_SUGGESTED} chars recommended, <={SUBJECT_LEN_MAX} max"
        )
        print("  - NO AI attribution (Co-Authored-By with AI, 'Generated by', etc.)")
        print("  - NO ticket references in body (use PR description)")
        return False

    print(f"{label}: valid")
    return True


def _git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], check=True, capture_output=True, text=True
    ).stdout


def commits_in_range(base: str, head: str) -> list[str]:
    """
    First-parent commits in `base..head`, oldest first; none when `base` is unknown.

    A merged branch brings commits that were checked where they landed, so only
    first parents are walked. GitHub sends an all-zero base for a new ref.
    """
    if not base.strip("0"):
        return []
    try:
        _git("cat-file", "-e", f"{base}^{{commit}}")
    except subprocess.CalledProcessError:
        return []
    return _git("rev-list", "--first-parent", "--reverse", f"{base}..{head}").split()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate a commit message against conventional commit rules."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--message-file",
        metavar="FILE",
        help="Path to file containing the commit message",
    )
    group.add_argument("--message-text", metavar="TEXT", help="Commit message text")
    group.add_argument(
        "--range",
        nargs=2,
        metavar=("BASE", "HEAD"),
        help="Check every first-parent commit in BASE..HEAD",
    )
    args = parser.parse_args()

    if args.range:
        commits = commits_in_range(*args.range)
        if not commits:
            print("No commits to check")
        results = [
            report(
                _git("log", "-1", "--format=%h %s", sha).strip(),
                _git("log", "-1", "--format=%B", sha),
            )
            for sha in commits
        ]
        return 0 if all(results) else 1

    if args.message_file:
        if args.message_file == "-":
            message = sys.stdin.read()
        else:
            with open(args.message_file, encoding="utf-8") as f:
                message = f.read()
        message = strip_git_comments(message)
    else:
        message = args.message_text

    return 0 if report("Commit message", message) else 1


if __name__ == "__main__":
    sys.exit(main())
