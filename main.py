"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps, in English, for saving the edible
top layer of a pot of freshly cooked rice whose bottom has scorched.
The steps stop the cooking without stirring char upward, lift only
the pale rice clear of the crust, then use a bread slice under a
cover to absorb the burnt smell before a gentle fork-fluff keeps
the grains separate instead of mushy.
"""

import os

STEPS = [
    "1. Off heat, lid on, pot on a damp towel 5 min. Never stir - it drags char through good rice.",
    "2. Spoon pale top rice into a warm bowl, stopping above the crust; leave dark bits behind.",
    "3. Cover with a bread slice 5 min to absorb burnt smell, discard, fluff gently with a fork.",
]

ENTRY = "\n".join(STEPS) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise SystemExit("entry.txt read-back mismatch")
    if not 1 <= len(written) <= 280:
        raise SystemExit("entry.txt length out of range")
    if len([line for line in written.splitlines() if line.strip()]) != 3:
        raise SystemExit("entry.txt must hold exactly three steps")


if __name__ == "__main__":
    main()
