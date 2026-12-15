#!/usr/bin/env python3
"""Write the Lock the Character formula to /output/entry.txt.

Gate: UTF-8 text, 1-1000 characters. Stdlib only.
Set MAKEFUN_OUTPUT_DIR to test locally without touching /output.
"""
import os
from pathlib import Path

ENTRY = """LOCK PIP (original): teal bob, amber eyes, 3 heads tall, mustard hoodie, red scarf, sneakers; teal/mustard/coral, flat 2D, cel shade.
1 SHEET: front/side/back/3-4, 6 expressions, hands/feet; face/full/outfit crops=pip_v1. No mid-story redesign.
2 SHOT: [pip_v1]+same face/hair/outfit/palette/proportions+action+place+35mm eye-level+light+style. Neg: new outfit, 6 fingers, morph, text, drift.
3 LOCK: ref .75, LoRA .8 (20 crops), seed 4242+shot#, CFG5, denoise .55; props/bg fixed/scene; end-frame N=start N+1; cut on action, keep eyeline.
4 VOICE: one clone, pitch+0 speed.95; record first, 2.5 words/s, .3s breaths; lip-sync final audio A/E/I/O/U/M; no re-voice after.
5 MIX LUFS: dialogue-14, music-28, ambience-32, SFX-20; duck music-6dB under speech; one reverb/place.
6 FINISH: 24fps; edit>2x upscale>interp pans>deflicker; inpaint hands/eyes via pip_v1; 1080x1920+16:9 H.264, captions+sidecar.
FIX drift:ref.85/denoise.45/same seed; lip slip:shift 80ms; flicker:lock seed+temporal denoise."""

def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")

if __name__ == "__main__":
    main()
