import asyncio
import edge_tts
import os 

async def generate_audio() -> None:
    os.makedirs("output" , exist_ok=True)

    text = "Hello ronak , this is high quality neural text to speech running without GPU."

    # communicate = edge_tts.Communicate(text , "en-US-AriaNeural")

    communicate = edge_tts.Communicate(text , "hi-IN-SwaraNeural")

    await communicate.save("output/edge_output_hi.mp3")

    print("audio generated successfully!")

asyncio.run(generate_audio())
