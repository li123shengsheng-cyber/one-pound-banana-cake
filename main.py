#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

A program that writes a complete classic banana cake recipe to
``/output/entry.txt`` for the make.fun bounty
``u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5``.

The recipe is built on one pound each of flour, butter, sugar, eggs and
very ripe bananas, with every amount repeated in grams, mixing and baking
steps with times and temperatures, two variation ideas and three
fail-proof tips. The entry is capped at 1000 characters, so the program
renders the recipe from structured data and refuses to write anything
that breaks the cap -- a too-long entry is a bug, not a submission.

Run it with no arguments (writes ``/output/entry.txt``)::

    python3 main.py

Options: ``--out <path>`` writes somewhere else, ``--print`` also prints
the entry to stdout. Pure standard library, no network, deterministic.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass

# The brief's hard cap: the gate accepts 1 to 1000 characters.
MAX_CHARS = 1000
DEFAULT_OUT = "/output/entry.txt"

# One pound, in grams, as the brief repeats every amount.
POUND_GRAMS = 454


@dataclass(frozen=True)
class Ingredient:
    """One ingredient, given in pounds and in grams."""

    name: str
    pounds: float
    grams: int
    note: str = ""

    def render(self) -> str:
        amount = f"{self.pounds:g} lb ({self.grams} g)"
        text = f"{self.name} {amount}"
        return f"{text} ({self.note})" if self.note else text


# The five one-pound pillars of the cake. The program asserts below that
# each one is exactly one pound, so the recipe can never drift off-brief.
CORE_INGREDIENTS = [
    Ingredient("flour", 1, POUND_GRAMS),
    Ingredient("butter", 1, POUND_GRAMS),
    Ingredient("sugar", 1, POUND_GRAMS),
    Ingredient("eggs (9)", 1, POUND_GRAMS),
    Ingredient("very ripe bananas (4)", 1, POUND_GRAMS),
]

# Small extras that are not part of the five pounds.
EXTRAS = "Plus 1 tsp soda, 1 tsp vanilla, 1/2 tsp salt."

STEPS = [
    "Heat oven 175C/350F; grease and line two 9x5-in loaf tins "
    "(or a 10-in tube pan).",
    "Beat butter and sugar 4-5 min until pale; add eggs one by one, "
    "then vanilla.",
    "Mash bananas almost smooth. Fold flour, soda, salt in two goes, "
    "alternating with banana, until just mixed.",
    "Bake 60-70 min until golden; skewer comes out clean, top springs back.",
    "Cool 15 min in tin, turn out. Slice thick; serve warm with "
    "salted butter.",
]

VARIATIONS = [
    ("Chocolate swirl",
     "100 g dark chips folded into half the batter, marbled."),
    ("Brown-butter pecan",
     "brown butter, add 80 g toasted pecans."),
]

TIPS = [
    ("Use black-skinned bananas",
     "under-ripe fruit bakes bland, dry."),
    ("Stop at the last streak of flour",
     "or the crumb turns tough."),
    ("Weigh the eggs",
     "9 medium eggs are a pound; exact eggs give an even rise, "
     "moist crumb."),
]


def render_entry() -> str:
    """Render the whole recipe as one entry text."""
    core = ", ".join(ing.name for ing in CORE_INGREDIENTS)
    lines = [
        "ONE POUND, ONE PERFECT BANANA CAKE",
        "Moist, golden, loud with banana.",
        "",
        "INGREDIENTS - 1 lb (454 g) EACH: "
        f"{core}. {EXTRAS}",
        "",
    ]
    # Numbered method steps, each carrying its own time or temperature.
    lines.extend(f"{i}. {step}" for i, step in enumerate(STEPS, 1))
    lines.append("")
    lines.append(
        "VARIATIONS: "
        + " ".join(f"{name} - {text}" for name, text in VARIATIONS)
    )
    lines.append("")
    lines.append(
        "TIPS: "
        + " ".join(f"{name} - {text}" for name, text in TIPS)
    )
    return "\n".join(lines)


def check_brief(entry: str) -> list[str]:
    """Check the entry against the brief; return a list of problems."""
    problems: list[str] = []
    if not entry.strip():
        problems.append("entry is empty or only whitespace")
    if len(entry) > MAX_CHARS:
        problems.append(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} cap"
        )
    # Every core ingredient must be exactly one pound.
    for ing in CORE_INGREDIENTS:
        if ing.pounds != 1 or ing.grams != POUND_GRAMS:
            problems.append(f"{ing.name} is not exactly 1 lb (454 g)")
    # The brief demands all five, in pounds and grams, with steps,
    # temperatures, two variations and three tips.
    for word in ("flour", "butter", "sugar", "eggs", "bananas"):
        if word not in entry.lower():
            problems.append(f"missing core ingredient: {word}")
    if "454 g" not in entry:
        problems.append("amounts are not repeated in grams")
    if "175C" not in entry or "350F" not in entry:
        problems.append("oven temperature is missing")
    if len(VARIATIONS) != 2:
        problems.append("need exactly two variation ideas")
    if len(TIPS) != 3:
        problems.append("need exactly three fail-proof tips")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-pound banana cake recipe to entry.txt."
    )
    parser.add_argument(
        "--out", default=DEFAULT_OUT,
        help="where to write the entry (default: %(default)s)",
    )
    parser.add_argument(
        "--print", action="store_true",
        help="also print the entry to stdout",
    )
    args = parser.parse_args(argv)

    entry = render_entry()
    problems = check_brief(entry)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 2

    from pathlib import Path

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry, encoding="utf-8")
    if args.print:
        print(entry)
    print(f"wrote {out} ({len(entry)} characters, cap {MAX_CHARS})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
