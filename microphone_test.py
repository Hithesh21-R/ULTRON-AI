
"""
ULTRON AI - Microphone and Speech Recognition Test

Implementation: Hithesh Raj
Framework: Faster Whisper
"""

import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel

SAMPLE_RATE = 16000
DURATION = 5


def record_audio():
    print("[ULTRON] Microphone activated.")
    print("[ULTRON] Speak now...")

    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32"
    )

    sd.wait()

    print("[ULTRON] Recording completed.")
    return np.squeeze(audio)


def recognize_speech(audio):
    print("[ULTRON] Processing your voice...")

    model = WhisperModel(
        "base",
        device="cpu",
        compute_type="int8"
    )

    segments, info = model.transcribe(
        audio,
        beam_size=5
    )

    text = " ".join(
        segment.text.strip()
        for segment in segments
    )

    print(f"[ULTRON] Language: {info.language}")
    print(f"[USER] {text}")

    return text


def main():
    print("=" * 45)
    print("    ULTRON AI - VOICE SYSTEM TEST")
    print("=" * 45)

    try:
        audio = record_audio()
        text = recognize_speech(audio)

        if text.strip():
            print("[STATUS] Voice recognition successful.")
        else:
            print("[STATUS] No speech detected.")

    except Exception as error:
        print(f"[ERROR] {error}")


if __name__ == "__main__":
    main()
