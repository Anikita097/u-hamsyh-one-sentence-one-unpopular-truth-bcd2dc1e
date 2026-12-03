"""One Sentence, One Unpopular Truth — make.fun entry.

One brutally honest, slightly unpopular truth about everyday life,
in a single sentence: people don't want your honest opinion, they
want an audience that agrees with them. The program writes that one
sentence, and nothing else, to /output/entry.txt so the house judge
can read it. The entry is deterministic: every run writes the exact
same text, so the two grading runs agree byte for byte. It must fit
the gate: 1 to 200 UTF-8 characters, not only white space, and it
must be exactly one sentence.
"""

import os

# Revision 2: sharper — "honest opinion" is a request for a witness,
# not a verdict. The sting is in the second clause: agree, but make it
# sound like your own idea.
LINE = (
    "Nobody actually wants your honest opinion - they want an audience "
    "that agrees with them, and 'just be honest with me' means 'tell me "
    "I'm right, but make it sound like your idea'."
)


def main() -> None:
    """Write the one-sentence truth to /output/entry.txt (no trailing newline)."""
    # The gate only accepts 1 to 200 characters and the brief allows
    # exactly one sentence: fail loudly here rather than shipping an
    # entry the judge never sees.
    assert 1 <= len(LINE) <= 200, (
        f"truth is {len(LINE)} chars, gate needs 1-200"
    )
    assert LINE.count(".") == 1 and LINE.rstrip().endswith("."), (
        "entry must be exactly one sentence"
    )
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
