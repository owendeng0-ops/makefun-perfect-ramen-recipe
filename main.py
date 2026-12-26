"""One-Line Recipe for the Perfect Bowl of Ramen.

The line is built like the bowl itself, in the order a cook
actually moves: broth first (chicken backs, ginger, scallion,
a real simmer time), then the tare whisked in off the heat so
the miso never boils and turns grainy, then noodles with an
exact 90-second boil, then toppings a person can picture —
the jammy egg timed to the half minute, corn, scallion
greens — and black garlic oil last, because that dark,
sweet, almost burnt spoonful is the thing people remember
after the bowl is empty. Tahini is the quiet trick: it gives
a weeknight chicken broth the body of a long tonkotsu
without the twelve hours.

The program writes that one sentence to /output/entry.txt,
UTF-8, inside the 1-200 character gate, and nothing else.
"""

import os
from pathlib import Path

LINE = (
    "Simmer chicken backs, ginger, scallion 40 min; whisk "
    "miso, tahini, chili crisp into hot broth off heat; add "
    "noodles boiled 90 sec, a 6½-min egg, corn, scallion "
    "greens, black garlic oil last."
)

# The gate: one text, 1 to 200 characters, UTF-8, not only
# whitespace. One sentence, so no line breaks either.
MIN_CHARS = 1
MAX_CHARS = 200


def check_line(line: str) -> str:
    """Confirm the recipe fits the gate before writing it.

    Length is counted in characters, not bytes — the half in
    "6½-min" is one character but two UTF-8 bytes, and the
    gate counts characters, so len() is the honest measure.
    A stray newline would turn one recipe line into two, so
    that is checked here rather than at the sealed gate.
    """
    assert "\n" not in line and "\r" not in line, (
        "the entry must be a single line"
    )
    assert line == line.strip(), "no leading or trailing whitespace"
    assert line.strip(), "the entry must not be only whitespace"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"recipe is {len(line)} characters, gate is "
        f"{MIN_CHARS}-{MAX_CHARS}"
    )
    # The recipe must actually name its parts: broth, seasoning,
    # noodles with a time, and something on top. If a future
    # edit drops one, fail loudly here instead of entering a
    # bowl with no noodles in it.
    for part in ("Simmer", "miso", "noodles boiled", "egg"):
        assert part in line, f"recipe is missing {part!r}"
    # One sentence means one full stop, at the very end; the
    # semicolons carry the steps so the cook never has to
    # stop reading mid-bowl.
    assert line.endswith(".") and line.count(".") == 1, (
        "the recipe must be a single sentence"
    )
    # Round-trip through UTF-8 so an encoding problem fails
    # on my machine, not in the grader's sandbox.
    assert line.encode("utf-8").decode("utf-8") == line
    return line


def output_path() -> Path:
    """Where the grader reads the text.

    In the sandbox that is /output/entry.txt; the
    MAKEFUN_OUTPUT_DIR variable stands in for /output when
    I run the entry locally to check it.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    line = check_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {path} ({len(line)} characters)")
    print(line)


if __name__ == "__main__":
    main()
