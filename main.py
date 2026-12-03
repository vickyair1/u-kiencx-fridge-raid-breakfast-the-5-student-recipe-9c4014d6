#!/usr/bin/env python3
"""Fridge Raid Breakfast — entry program.

Writes one 10-minute high-protein student recipe, 1-1000 characters,
to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = """Silky Egg-Ribbon Oat Bowl — serves 1, one pan, about 9 minutes
Ingredients: 50g rolled oats; 300ml water; 3 eggs; 80g frozen peas (or mixed veg); 150g plain yogurt; 1 slice bread; salt, black pepper, chilli flakes.
1. (0:00) Put oats, water and a pinch of salt in a pan. Bring to a simmer, stirring now and then.
2. (2:00) Stir in the frozen peas. Simmer 3 minutes, stirring, until the oats are silky and the peas hot.
3. (5:00) Beat the eggs in a mug. Drizzle in slowly, stirring, so they set in soft ribbons. Cook 1 minute.
4. (6:30) Off the heat: swirl in half the yogurt, black pepper and chilli flakes. Toast the bread (toaster or dry pan, 1 minute).
5. (8:00) Spoon into a bowl, dollop the rest of the yogurt on top, extra pepper. Eat with toast soldiers for dipping.
Protein: about 36g (3 eggs 18g + yogurt 5g + oats 6g + bread 3g + peas 4g, rough figures).
Creamy, peppery, sweet pea pops, crisp toast — one pan, one mug, fed before your first lecture."""


def validate(text: str) -> bytes:
    # Sealed gate: UTF-8 text of 1 to 1000 characters, not only white space.
    data = text.encode("utf-8")
    assert data.decode("utf-8") == text
    assert 1 <= len(text) <= 1000, f"char count {len(text)} outside 1..1000"
    assert text.strip(), "entry is only white space"
    assert text == text.strip(), "edge padding present"
    # Brief structure: catchy name first, then amounts, numbered steps,
    # and an honest protein figure.
    lines = text.split("\n")
    assert lines[0].startswith("Silky Egg-Ribbon Oat Bowl"), "name must lead"
    for needed in ("50g rolled oats", "300ml water", "3 eggs",
                   "80g frozen peas", "150g plain yogurt", "1 slice bread"):
        assert needed in text, f"missing amount: {needed}"
    for step in ("1. (0:00)", "2. (2:00)", "3. (5:00)", "4. (6:30)", "5. (8:00)"):
        assert step in text, f"missing timed step: {step}"
    assert "Protein: about 36g" in text, "protein figure missing"
    # Protein maths must add up: 18 + 5 + 6 + 3 + 4 = 36.
    assert 18 + 5 + 6 + 3 + 4 == 36
    # Nothing outside the student fridge list beyond basic seasoning.
    for banned in ("cheese", "cheddar", "garlic", "butter", "oil", "milk"):
        assert banned not in text.lower(), f"outside fridge list: {banned}"
    return data


def main() -> None:
    data = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
