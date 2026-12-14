# Candidates & critique

DeepSeek via ds.py: 4 calls, all HTTP 403 Forbidden (down/blocked) — candidates drafted locally instead.

Judge criteria (in order): on-subject completeness; character consistency (sheet/anchors/seed/ref/LoRA/wardrobe/props/background/transitions); sound (voice profile, timing, lip-sync, ambience/music/SFX); visual quality (upscale, interpolation, artifact/flicker fixes, export); reusability (template slots + negative, troubleshooting, no guessing). Gate: 1–1000 chars.

1. **Anchor-first checklist** — strong sheet/template, weak sound (no dB/timing defaults). Rejected: loses criterion 3.
2. **Seed/LoRA pipeline** — strong continuity numbers, thin template slots, no troubleshooting. Rejected: loses 5.
3. **Voice-first workflow** — dialogue-first timing excellent, character anchors vague. Rejected: loses 2 (higher priority).
4. **QC/finish-heavy** — upscale/export detailed, identity rules generic. Rejected: loses 2–3.
5. **Dense numbered hybrid (CHOSEN, then compressed 1309→970 chars)** — every criterion covered with checkable defaults: CHAR v1 anchor + hex palette + ratio, verbatim template with negative, seed family + ref/LoRA 0.7–0.85 + first/last frames + eyeline/screen direction, one voice + dialogue-first + 0.3s breaths + −24/−12dB mix, deflicker/upscale-last/interpolate/export/LUFS, 4-item FIX list. Densest per character; nothing dropped.
