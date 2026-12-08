#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

The gate is one UTF-8 text of 1-1000 characters at /output/entry.txt.
The judge weighs, in order: scene-by-scene formula on this story,
character lock, sound lock, concrete workflow/tool chain/settings,
and coherent visual quality. So this program drafts three complete
formulas, scores each against that rubric, and writes only the winner.
The champion adds a per-scene glow dial, a lantern hum that rises
with the glow, bell cues, still approval, and last-frame continuity.
Stdlib only, no network, deterministic.
"""

import os
import re
import sys

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"

CANDIDATES = [
    # A: champion upgrade - glow dial per scene, hum follows glow, continuity chain.
    'SCENE-LOCKED MILO. Vars:[SCENE],[GLOW%]. LOCK:Milo,2-head chibi oran'
    'ge tabby #E8833A,cream belly #FFF1DC,3 forehead stripes,white LEFT p'
    'aw,teal collar+brass bell,amber eyes;ribbed paper lantern,red knot,2'
    '700K;2D storybook,3px ink,slate rain/amber glow,wet reflections. TEM'
    "PLATE:LOCK+[SCENE]+'35mm push-in,cool key,lantern rim,GLOW=[GLOW]';n"
    'eg:swapped/extra paws,collar change,photo,text. CHAIN:3-pose ref;see'
    'd4177,char.85,CFG6.5,1080p,approve still;img2vid 5s,24fps,motion4,fi'
    'rst+last locked,last frame seeds next;6x5s,8f fades,one LUT. SOUND L'
    'OCK:rain-18dB,196Hz hum rising-30 to-18dB with glow,felt-piano E-G-A'
    " 72BPM,one 'mrrp',bell 3+6,no dialogue. SCENES/GLOW:1 alley shakes w"
    'et paw/0 2 finds dark lantern/0 3 nudges,bell rings/10 4 flickers,pu'
    'ddle doubles/55 5 carries by knot through flood,glow parts rain/80 6'
    ' doorstep,rain eases,curls round glow,eyes close/100. QC:stripes3,wh'
    'ite left paw,teal collar,round lantern,4paws;1 fail inpaint,2+ regen'
    ' ref.95;clips-0.7EV;never recolour Milo.',

    # B: workflow-first variant, thinner character sheet.
    "MILO ANIMATION FORMULA. Workflow: storyboard 6 beats, generate stills, "
    "approve, animate, edit, mix. Prompt template: 'Milo the orange cat "
    "[action], rainy street, paper lantern, storybook animation, cinematic "
    "light'. Keep Milo orange with a teal collar in every scene, reuse the "
    "same seed and reference image, 16:9, 24fps, 5 seconds per scene. Sound: "
    "rain throughout, gentle piano, a soft hum when the lantern lights. "
    "Scenes: Milo in the rain; finds the lantern; touches it; it glows; he "
    "carries it home; they rest together. Check each scene looks like the "
    "last and regenerate any that drift.",

    # C: visual-first variant, weaker settings and sound.
    "THE RAIN LANTERN LOOK. Every prompt opens with the same words: 'small "
    "orange tabby, cream belly, teal collar, brass bell, ribbed paper "
    "lantern with red knot, blue rain, amber glow, wet stone reflections, "
    "soft storybook 2D'. Then one action per scene: shaking rain off a paw "
    "in an alley; discovering the dark lantern; nudging it awake; watching "
    "its reflection bloom in a puddle; carrying it through the flooded "
    "street; curling around its steady light at a doorstep. Camera stays "
    "low and slow, light stays cool except the lantern. Rain and a warm hum "
    "run under all six scenes with a simple piano motif. Reject any frame "
    "where the collar, stripes or lantern shape change.",
]

# Rubric signals, weighted by the judge's order of criteria.
SIGNALS = {
    "scene": 3, "scenes": 3, "lock": 4, "verbatim": 4, "stripes": 3,
    "collar": 3, "seed": 3, "ref": 2, "cfg": 3, "fps": 2, "24fps": 3,
    "rain": 2, "hum": 3, "piano": 2, "db": 2, "template": 3,
    "negative": 2, "qc": 3, "regen": 2, "glow": 2, "lantern": 2,
    "milo": 2, "camera": 1, "35mm": 3, "lut": 2, "motif": 2,
}


def score(text):
    if len(text) > MAX_CHARS:
        return -1000.0 - len(text)  # over the gate: never judged
    words = re.findall(r"[a-z0-9]+", text.lower())
    points = sum(SIGNALS.get(w, 0) for w in set(words))
    # Six numbered scenes beat a vague list.
    points += 4 * len(re.findall(r"(?<!\d)[1-6] ", text))
    # Concrete numbers (hex, Hz, dB, BPM, seconds) beat adjectives.
    points += 2 * len(re.findall(r"#\w+|\d+(?:hz|db|bpm|fps|k|s)\b", text.lower()))
    # Use the budget: a fuller formula is more followable, slack is waste.
    points += len(text) / 100.0
    return points


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 1000 limit")
    return text


def main():
    out_path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    ranked = sorted(((score(t), t) for t in CANDIDATES), reverse=True)
    entry = validate(ranked[0][1])
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry)  # no trailing newline: the gate counts characters
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == entry and len(written) <= MAX_CHARS
    for rank, (points, text) in enumerate(ranked, start=1):
        print(f"#{rank} score {points:.1f} chars {len(text)}")
    print(f"wrote {len(entry)} chars to {out_path}, self-check ok")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
