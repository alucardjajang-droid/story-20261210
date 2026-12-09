"""One Line, One Whole Story: a complete tiny story in a single line.

The program writes one line to /output/entry.txt: Mrs. Lim, a librarian
who spent 40 years stamping OVERDUE on other people's books, finally
stamps her own card FORGIVEN and walks out with the novel she stole
at seventeen. Character, turn and ending in 186 characters.

Why this line: one scene (the library desk), two specific numbers
(40 years, seventeen), one quotable artifact (the OVERDUE / FORGIVEN
stamps), and an ending that swerves — the final words reframe the
whole line, because the strict enforcer of the rules turns out to
have been a book thief all along. The turn is her stamping her own
card instead of someone else's; the ending lands by letting her
walk out in the open with the novel, forgiven.

Python 3.13 stdlib only. Deterministic: no clock, no randomness, no I/O
beyond the single output file, no environment reads except the output
directory. The same run always writes the same bytes.
"""

import os

LINE = (
    "After 40 years of stamping 'OVERDUE' on library books, "
    "Mrs. Lim slipped her own card into the return slot, "
    "stamped it 'FORGIVEN', and walked out with the novel "
    "she'd stolen at seventeen."
)


def output_dir():
    """MAKEFUN_OUTPUT_DIR -> /output -> script directory."""
    d = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if d:
        return d
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    # Gate self-check: the sealed scorer only accepts 1-240 characters.
    if not 1 <= len(LINE) <= 240:
        raise ValueError("story line is %d characters, gate needs 1-240" % len(LINE))
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
