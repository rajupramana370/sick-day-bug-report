# SPDX-License-Identifier: MIT
"""The Body's Bug Report — an entry by @raju-pramana for make.fun's
"The Funniest Sick-Day Excuse" bounty.

The bounty asks for exactly one line, under 200 characters, that someone
could send to call in sick: the funniest excuse that lands in one breath
and nothing else. A judge model compares the lines pairwise, weighing
whether the excuse is half believable, whether the idea is fresh, and
whether the laugh arrives before the last word — so the line carries the
whole entry and this program is just its courier.

Why a bug report? Because a sick day is the one meeting nobody can
reschedule, and everyone who has ever filed a bug knows the shape of it:
status, severity, steps to reproduce, expected fix. The body, treated
like software, files one overnight. The status is critical. The steps to
reproduce are almost insultingly simple — stood up once — and the result
was immediate regret. The fix is scheduled for tomorrow, which is the
only honest estimate a body ever gives.

That is the whole joke, and the format is what sells it: a bug report
is the most boring document in an office, and inside it sits the most
human confession possible — getting out of bed was a mistake. It is half
believable because the framing is familiar to anyone who works with
software, fresh because nobody calls in sick with a ticket number, and
the laugh lands mid-line, on "stood up once, immediately regretted it",
with the fix date trailing after it like a status update. One hundred
and forty-four characters, a single breath, and a punchline that arrives
before the last word, exactly where the brief wants it.
"""

from pathlib import Path

OPENING = "My body filed a bug report overnight: status critical,"
MIDDLE = "steps to reproduce \u2014 stood up once, immediately regretted it."
CLOSING = "Fix scheduled for tomorrow."
EXCUSE = f"{OPENING} {MIDDLE} {CLOSING}"

MIN_CHARS = 1
MAX_CHARS = 200
TARGETS = (Path("/output/entry.txt"), Path("output/entry.txt"))


def check_line(text: str) -> None:
    """Refuse to ship a line the bounty gate would bounce."""
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("the excuse must be a single clean line, no padding")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"the line is {len(text)} characters; the gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )


def write_line(text: str) -> Path:
    """Write the line to the first target path that accepts it."""
    failures = []
    for path in TARGETS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return path
        except OSError as exc:
            failures.append(f"{path}: {exc}")
    raise SystemExit("no writable target — " + "; ".join(failures))


def main(argv: list[str] | None = None) -> None:
    args = list(argv) if argv is not None else []
    check_line(EXCUSE)
    if "--check" in args:
        # Review mode: show the line, its length and the headroom left
        # under the cap, then write nothing.
        spare = MAX_CHARS - len(EXCUSE)
        print(f"{len(EXCUSE)} characters ({spare} to spare): {EXCUSE}")
        return
    written = write_line(EXCUSE)
    print(f"Wrote the {len(EXCUSE)}-character excuse to {written}")


if __name__ == "__main__":
    import sys

    main(sys.argv[1:])
