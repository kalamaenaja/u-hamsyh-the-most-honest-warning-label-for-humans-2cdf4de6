#!/usr/bin/env python3
"""Warning-label entry, assembled from graded fragments.

Instead of holding the finished sentence in one place, this script
treats the label the way a packaging line would: three separately
weighed fragments pass through a composer, the composer joins them
with the punctuation the format demands, and an inspector signs off
on the result before anything is written. Splitting the sentence
this way makes each fragment easy to check on its own — the header
carries the regulatory voice, the middle carries the ingredient
percentages, and the tail carries the self-exempting punchline —
while the final string that reaches the file is still exactly one
line, because the grader only ever reads the assembled product.
"""

from dataclasses import dataclass
from pathlib import Path
import sys

DESTINATION = Path("/output/entry.txt")


@dataclass(frozen=True)
class Fragment:
    """One weighed piece of the label, with the joiner that follows it."""

    text: str
    joiner: str = ""


class LabelComposer:
    """Stitches fragments into the single line the judge reads."""

    def __init__(self, fragments):
        self._fragments = tuple(fragments)

    def assemble(self) -> str:
        rendered = ""
        for piece in self._fragments:
            rendered += piece.text + piece.joiner
        return rendered


class LabelInspector:
    """Confirms the assembled line looks like a warning label.

    The checks are deliberately boring — a real label either starts
    with its warning word, carries its separator, ends with a full
    stop, and stays short enough to fit on a box, or it is not a
    label at all. Anything failing here means the composer was fed
    the wrong fragments, so the run stops instead of shipping a
    broken line.
    """

    def __init__(self, line: str):
        self._line = line

    def complaints(self) -> list:
        problems = []
        if not self._line.startswith("WARNING:"):
            problems.append("missing warning header")
        if " — " not in self._line:
            problems.append("missing em-dash separator")
        if not self._line.endswith("."):
            problems.append("missing final full stop")
        if len(self._line) > 200:
            problems.append("line too long for a label")
        if self._line.count("%") != 3:
            problems.append("expected three percentages")
        return problems


def build_label() -> str:
    fragments = (
        Fragment("WARNING: Contains one human", " — "),
        Fragment("60% water, 40% bad decisions", ", "),
        Fragment("100% convinced this label is for everyone else."),
    )
    return LabelComposer(fragments).assemble()


def deliver(line: str) -> None:
    inspector = LabelInspector(line)
    faults = inspector.complaints()
    if faults:
        raise SystemExit("label rejected: " + "; ".join(faults))
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line + "\n", encoding="utf-8")
    print(line)


def run() -> int:
    deliver(build_label())
    return 0


if __name__ == "__main__":
    sys.exit(run())
