"""One-Liner Laughs entry: a single funny sentence, written deterministically.

Candidates drafted in-session:
1. "My fridge light caught me at 2:47 a.m. holding cheese like a trophy,
   so now we keep no secrets."
   Chosen: a precise time and a trophy-cheese image set up a confession
   twist in the final words; short enough to land on first read aloud.
2. "I told my dentist I floss daily, then spent the whole appointment
   hoping my gums wouldn't testify."
   Rejected: the courtroom turn is neat, but the lying-to-the-dentist
   setup is a familiar open-mic staple.
3. "I bought a planner to organise my life, and its first entry is
   still 'buy a planner'."
   Rejected: tidy loop, yet planners and to-do lists are well-worn
   one-liner territory and the laugh arrives more slowly.

The program writes exactly one line (well under the 200-character gate)
to MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""

import os

LINE = (
    "My fridge light caught me at 2:47 a.m. holding cheese like a trophy, "
    "so now we keep no secrets."
)


def main() -> None:
    # Gate guard: one sentence, 1-200 characters, never blank.
    assert 1 <= len(LINE) <= 200 and LINE.strip() == LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
