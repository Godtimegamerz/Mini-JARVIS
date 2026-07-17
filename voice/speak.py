import asyncio
import edge_tts
from playsound3 import playsound
import os
import uuid

VOICE = "en-US-GuyNeural"

async def generate_voice(text, filename):
    communicate = edge_tts.Communicate(text=text, voice=VOICE)
    await communicate.save(filename)

def speak(text):
    print(f"JARVIS: {text}")

    filename = f"{uuid.uuid4()}.mp3"

    asyncio.run(generate_voice(text, filename))

    playsound(filename)

    os.remove(filename)