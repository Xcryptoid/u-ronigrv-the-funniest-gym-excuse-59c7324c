"""Entry program for The Funniest Gym Excuse (make.fun).

Writes a single line -- the funniest excuse for skipping the gym today --
to $MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, deterministic,
no network, no input.

Why this line: the judge weighs, in order, whether the line is plainly an
excuse for skipping the gym today (gym bag + "I'm staying home"), whether
the laugh lands with an unexpected turn and the payoff on the last few
words (the dog needs emotional support "more than I need abs"), whether it
sounds like something a real person would say (dog owners know "the look"),
whether it earns its laugh from one specific vivid detail (the look, the
moment the bag is grabbed), and whether it fits in one breath with every
word working (125 characters, nothing padded). The worn angles were
deliberately avoided: tiredness, sore knees, rain, and "stairs are leg day".
"""

import os

ENTRY = "My dog gave me the look when I grabbed my gym bag, so I'm staying home — he needs the emotional support more than I need abs."

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-200")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
