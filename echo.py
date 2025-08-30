from gtts import gTTS
from pydub import AudioSegment


text = """Welcome to EchoVerse! This is your AI-powered audiobook tool,
bringing stories to life with natural voices and music."""
tts = gTTS(text, lang="en")
tts.save("narration.mp3")


narration = AudioSegment.from_mp3("narration.mp3")
background = AudioSegment.from_mp3("background_music.mp3")  

background = background - 15 

background = background * (len(narration) // len(background) + 1)


final_audio = background.overlay(narration)


final_audio.export("EchoVerse_Audiobook_with_Music.mp3", format="mp3")

print("✅ Audiobook with background music created: EchoVerse_Audiobook_with_Music.mp3")