"""Scene-Locked: The Milo Animation Formula.

Writes the formula text to /output/entry.txt (or $MAKEFUN_OUTPUT).
Deterministic, stdlib only, no network.
"""

import os

FORMULA = """FORMULA: "Milo the Orange Cat and the Rain Lantern"
CHARACTER LOCK: orange tabby, white chest patch, white-tipped tail, green eyes, big head, red scarf; same every scene.
LOOK LOCK: teal-blue rain palette, amber lantern only warm, rain haze, 35mm, shallow DOF, 24fps, grain.
SOUND LOCK: rain bed, paw foley, city hum, one lantern chime; no dialogue, no swell till glow.
TEMPLATE: "[SCENE] — [ACTION], [LIGHT]. Milo: orange tabby, white chest patch, white-tipped tail, green eyes, big head, red scarf. Teal-blue rain, amber lantern only warm, 35mm, shallow DOF, 24fps, grain. Sound: [SOUND]. 16:9."
WORKFLOW: 1 locksheet 2 stills 3 motion 4 sound 5 check; reject scarf, tail-tip or eye drift.
TOOLCHAIN: Midjourney v6, seed 42, same negative; Runway Gen-4, 24fps, 16:9; Topaz 1080p; Audacity rain.
SCENES: 1 street: pads to glow. 2 alley: shakes off rain, first chime. 3 stall: nudges lantern, amber warms fur. 4 lights: chime blooms, rain eases. 5 wide: curled by lantern, all amber."""


def main() -> None:
    # Output path: $MAKEFUN_OUTPUT overrides the default /output/entry.txt.
    path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
