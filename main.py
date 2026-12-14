import os

ENTRY = "LOCKED LOOK 1)REF:gen front/side/back/3-4+6 expressions+full-body;pick master. Anchors verbatim every prompt:e.g.Milo,8,round face,copper bob+teal clip,amber eyes,freckles,mustard hoodie,navy shorts,red sneakers,3-head body,#E8A33D/#1E3A5F/#C93B2E. LoRA(20 imgs)/IP-Adapter ref.75. 2)SHOT:'[anchors],[action/emotion],[MS eye-level 35mm push-in],[place/time],[soft window+rim],[flat 2D,thick outline,cel shade] NEG extra fingers,morph,text,watermark,outfit change' Seed4200+shot#,CFG7,24fps,5s/clip. 3)CONTINUITY:same ref+seed family,locked wardrobe/props/bg,prop list/scene,match-cut action/eyeline,last frame=next first. 4)VOICE:one TTS/clone(warm boy,pitch+2,rate.95);all lines first,2.5w/s,.3s pauses;lip-sync final audio,check plosives. Mix-14LUFS:dialogue-6dB,ambience-24,music-20 ducked,SFX on action. 5)QC:deflicker,inpaint hands/face,upscale2x,12>24fps interp,grain.02,1080p H.264 16Mbps. FIX drift:ref.85,less motion;flicker:temporal denoise;voice shift:reuse profile,never regen/line."


def validate(text):
    """Validate the entry against the bounty constraints.

    The entry must be 1-1000 characters and cover all five required
    sections (reference, shot, continuity, voice, QC) so a truncated
    or incomplete draft can never be written out silently.
    """
    assert isinstance(text, str), "entry must be a string"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry must not be blank"
    for marker in ("1)REF:", "2)SHOT:", "3)CONTINUITY:", "4)VOICE:", "5)QC:"):
        assert marker in text, f"missing required section {marker}"
    assert "FIX drift:" in text, "missing drift-fix guidance"
    text.encode("utf-8")
    return text


def main():
    """Write the validated entry to /output/entry.txt.

    Strips only surrounding whitespace before validation so the
    character budget is spent on content, then writes exactly the
    validated text (no trailing newline) to keep the count stable.
    """
    text = validate(ENTRY.strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
