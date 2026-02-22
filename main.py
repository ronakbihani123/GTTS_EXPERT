from gtts import gTTS
import os

# create folder to store voice

os.makedirs("output",exist_ok=True)


text = "hello ronak , tts project voice is generated successfully"

tts = gTTS(text=text , lang="en")

file_path = "output/new_output_en.mp3"

tts.save(file_path)


print("audio generated successfully at :",file_path)