#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern - scene-locked animation formula.

Writes the formula to /output/entry.txt. Deterministic, stdlib only.
"""
import os

FORMULA = """MILO FORMULA — Milo the Orange Cat and the Rain Lantern
CHAR LOCK (use verbatim every prompt): Milo, orange tabby, cream belly, big amber eyes, pink nose, white chest patch, green scarf, white tail tip; 2D storybook watercolor, warm amber palette.
TEMPLATE: "[CHAR LOCK] + [scene] + [action] + [camera] + [light], 16:9, 24fps, seed 42, no text, no extra limbs."
SOUND LOCK: rain -18dB all scenes; lantern hum 220Hz + chime at glow; piano + strings 72bpm; no dialogue, meow SFX only.
WORKFLOW: 1) MJ v6.1 stills, seed 42, --ar 16:9 --style raw 2) Runway Gen-4 img2video, 5s clips, motion 5 3) Topaz upscale 1080p 4) DaVinci: LUT "Rainy Amber", denoise, -14 LUFS 5) QC every frame vs CHAR LOCK; reject drift.
SCENES: 1 Rainy street: Milo under awning, low angle, neon glow. 2 Puddle: close-up paws, ripples. 3 Lantern appears: glow grows, push-in. 4 Milo reaches it: eye-level, hum swells. 5 Glow spreads: wide, street gold, rain softens. 6 End: Milo curled by lantern, pull-back, fade to amber."""


def main() -> None:
    os.umask(0o022)
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
