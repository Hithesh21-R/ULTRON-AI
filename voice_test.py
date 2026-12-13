
"""
ULTRON AI - Neural Voice System Test

Implementation project: Hithesh Raj
Technology: Microsoft Edge TTS
"""

import asyncio
import edge_tts
import os

VOICE = "en-US-ChristopherNeural"
OUTPUT_FILE = "ultron_voice.mp3"


async def speak(text):
    print("[ULTRON] Generating neural voice...")

    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE,
        rate="-5%",
        volume="+0%",
        pitch="-10Hz"
    )

    await communicate.save(OUTPUT_FILE)

    print("[ULTRON] Voice generated successfully.")

    os.startfile(os.path.abspath(OUTPUT_FILE))


async def main():
    print("=" * 45)
    print("     ULTRON AI - NEURAL VOICE SYSTEM")
    print("=" * 45)

    message = (
        "Hello, Hithesh. "
        "All systems are operational. "
        "I am Ultron, your personal AI assistant. "
        "How may I assist you today?"
    )

    try:
        await speak(message)

    except Exception as error:
        print(f"[ERROR] {error}")


if __name__ == "__main__":
    asyncio.run(main())
