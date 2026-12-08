#!/usr/bin/env python3
"""Writes the Milo animation formula entry to /output/entry.txt.

Formula: a scene-locked prompt formula for AI animation video of
Milo the Orange Cat and the Rain Lantern -- character lock, sound
lock, look lock, five scene beats, pipeline and QC check.
"""

import os

FORMULA = (
    "THE MILO FORMULA. LOCK THE CAT: 'Milo, small orange tabby, round face, "
    "big amber eyes, pink nose, white chest patch, short tail, dark tail tip, "
    "head:body 1:1.2' -- identical wording in all five scene prompts; same "
    "seed 4471 for every keyframe. LOCK THE SOUND: rain loop -18dB, lantern "
    "hum 220Hz sine -24dB, soft piano + strings at 60bpm, one warm narrator; "
    "nothing else enters the mix. LOCK THE LOOK: 24fps, 16:9, teal shadows, "
    "amber highlights, grain 12, slow push-in camera. SCENES: S1 Milo "
    "shelters under an awning on a rainy street, cold blue light. S2 He finds "
    "the Rain Lantern glowing faintly in a puddle. S3 The lantern ignites; "
    "amber light floods the street, rain eases. S4 Milo carries it home; glow "
    "ripples on wet cobbles. S5 Milo asleep beside the lantern, glow steady. "
    "PIPELINE: Midjourney v6 keyframes --style raw -> Runway Gen-4 (motion 5) -> Topaz "
    "1080p -> DaVinci Resolve grade; mix -16 LUFS. QC before export: first and last frames "
    "side by side; cat, hum, grade must match."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"Wrote /output/entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
