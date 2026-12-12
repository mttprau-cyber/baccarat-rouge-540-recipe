"""Entry program: DIY amber-saffron home blend, inspired by the
public Baccarat Rouge 540 notes (v2).

The recipe is built so its numbers close: 120 drops of concentrate
(about 6 ml) plus 24 ml perfumer's alcohol makes a 30 ml spray at
20% strength. Base materials go in first, the saffron and jasmine
tops last; the blend rests, then macerates for weeks.

Writes the fixed text to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt), identical bytes on every run, standard library
only, no network, reads nothing outside the repository.
"""

import os

LINES = [
    "Amber-saffron home blend inspired by Baccarat Rouge 540 "
    "(30 ml, 20% strength).",
    "You need, from online perfumery suppliers: ambroxan (ambergris) "
    "and ethyl maltol as 10% solutions in DPG, Iso E Super, fir "
    "balsam absolute, saffron attar, jasmine absolute, cedarwood oil, "
    "oakmoss absolute 10%, perfumer's alcohol.",
    "Concentrate, 120 drops (6 ml) in a glass vial, base first: "
    "ambroxan 10% 36, Iso E Super 30, fir balsam 10, cedarwood 4, "
    "oakmoss 10% 2; then ethyl maltol 10% 24 for the sugar-cane "
    "sweetness; jasmine 6 and saffron 8 last, since saffron shouts "
    "if overdosed. Swirl, cap, rest 48 hours.",
    "Add 24 ml perfumer's alcohol, shake gently. Macerate 3-4 weeks "
    "in a dark cupboard, shaking weekly; it is settled when the "
    "alcohol bite fades and saffron melts into sweet amberwood.",
    "Wear 2 sprays on neck and wrists, never rubbed. Store cool and "
    "dark; patch-test first. Expect a warm, airy trail for 6-8 hours.",
]

RECIPE = "\n".join(LINES)


def main() -> None:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
