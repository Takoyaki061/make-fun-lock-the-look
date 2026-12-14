import os

TEXT = """LOCK THE LOOK.
1 ANCHOR once: front/side/back+6 expressions, lock face/eyes, hair+hex, outfit, 5-colour hex palette, head:body ratio, signature prop=CHAR v1. Change=v2, redo all.
2 TEMPLATE: "[CHAR v1]+[action/expression]+[camera lens/move]+[set/light]+[style]; NEGATIVE: new outfit, extra fingers, face morph, text." Vary action/camera only; cut on action.
3 CONTINUITY: same seed family; char-ref/LoRA/IP-Adapter 0.7-0.85 fixed; first+last-frame refs; freeze wardrobe/props/background; match eyeline+screen/light direction; 4 takes, keep on-model.
4 SOUND: one voice clone/preset, fixed pitch/pace/emotion; dialogue first, time shots to lines (0.3s breaths), lip-sync to final audio; ambience -24dB, music -12dB under speech, SFX on visible action.
5 QC: denoise/deflicker, fix hands/eyes or regenerate, upscale 2x last, interpolate 24/30fps; H.264 1080p+ high-bitrate, -14 LUFS.
FIX drift: \u2191ref \u2193motion; flicker: deflicker+lock seed; lips: shorten+re-sync; costume: re-paste anchor."""

def main():
    assert 1 <= len(TEXT) <= 1000, f"entry must be 1-1000 chars, got {len(TEXT)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
