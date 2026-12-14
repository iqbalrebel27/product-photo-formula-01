#!/usr/bin/env python3
"""The Product Photo Prompt Formula — make.fun entry.

Writes one reusable fill-in AI image prompt formula plus one filled
example to entry.txt in MAKEFUN_OUTPUT_DIR (default: output/).
Gate: UTF-8 text, 1-780 characters. Brief: under 120 words total.
"""
import os

ENTRY = """Swap only [PRODUCT] and [DETAIL]; every photo decision below is locked.
Template: Photorealistic studio e-commerce photo of [PRODUCT: color, material, item], centered, filling 85% of a square 1:1 frame. Background: seamless pure-white sweep, no horizon line. Lighting: large softbox upper-left at 45°, white fill card right, soft contact shadow beneath. Angle: eye-level three-quarter, front facing camera. Lens: 100mm macro, f/8, whole product sharp. Style: clean catalog packshot, true colors, crisp [DETAIL]; no props, hands, extra text, or watermark.
Example: a matte sage-green ceramic pour-over coffee dripper, same locked setup: white sweep, 45° softbox upper-left, fill right, eye-level three-quarter, 100mm f/8, crisp ribbed glaze, no props or text."""


def main() -> None:
    text = ENTRY.strip()
    # Gate + brief limits, enforced exactly.
    assert 1 <= len(text) <= 780, f"gate: {len(text)} chars"
    assert len(text.split()) < 120, f"brief: {len(text.split())} words"
    # Every photographic decision locked as a named slot.
    for slot in ("[PRODUCT", "[DETAIL]", "Background:", "Lighting:",
                 "Angle:", "Lens:", "Style:"):
        assert slot in text, f"missing slot {slot}"
    assert "Template:" in text and "Example:" in text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
