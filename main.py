from pathlib import Path

VISUAL_CONTINUITY_PART = (
    "LOCK THE LOOK: 1) Sheet first: front/side/3-4 face, full body, "
    "6 expressions, palette hex, outfit, props, proportions. Save REF.png, "
    "never regenerate. 2) Identity block verbatim in every prompt: "
    "'[name], [age], [face anchor], [hair], [outfit], [palette], [style]'. "
    "Vary only action/camera/background. 3) Continuity: same seed family, "
    "image-to-video from REF or last frame, LoRA/IP-Adapter 0.7-0.9, "
    "per-scene wardrobe/prop list, match cut on movement. 4) Template: "
    "'[identity], [action], [expression], [camera size+move], [lighting], "
    "[background], on-model' + negative: 'different face, outfit change, "
    "extra fingers, morphing, flicker'."
)

AUDIO_AND_FINISH_PART = (
    "5) Voice: one cloned/TTS profile, fixed pitch/speed; record dialogue "
    "first, animate to audio, lip-sync, cue ambience/music/SFX to action, "
    "duck music -12dB under speech. 6) Finish: best take, deflicker, "
    "interpolate 24fps, upscale 2x last, H.264 1080p CRF16. Checklist: "
    "face drift/outfit swap/vanished prop/voice change? Regenerate that "
    "shot, stronger reference."
)

ENTRY_TEXT = " ".join((VISUAL_CONTINUITY_PART, AUDIO_AND_FINISH_PART))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
