import os

FORMULA = """LOCK THE CHARACTER, LOCK THE LOOK
1) Reference sheet first: front/side/back + 6 expressions, neutral light. Fix anchors: face, hair silhouette+colour, outfit, palette hex, head:body ratio. Name her: "Mina — black bob, teal hoodie, amber eyes, 3-head chibi."
2) Shot prompt = [Mina anchors verbatim] + action + camera (lens/angle/move) + lighting + style, ending "same character, same outfit, no redesign". Negative: face drift, outfit change, extra fingers, text.
3) Continuity: one seed family; image-to-video from approved keyframe; LoRA/IP-Adapter 0.7-0.85 if available; lock wardrobe/props/background; cut on action, match eyelines.
4) Sound: one voice profile (age, accent, 150wpm); all lines in one pass; lip-sync to final audio; ambience -24dB, music -18dB under dialogue.
5) QC: upscale 2x, 24fps interpolation, deflicker, fix hands/eyes; export H.264, -14 LUFS.
Fixes: face drifts -> raise reference strength, shorten shot. Voice shifts -> regenerate whole scene, never patch one line."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
