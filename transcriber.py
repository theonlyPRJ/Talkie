import speech_recognition as sr
from deep_translator import GoogleTranslator

# Create recognizer for speech recognition
r = sr.Recognizer()
file_name = "transcript.txt"

with sr.Microphone() as source:
    print("Speak now:")
    audio = r.listen(source)

try:
    # Transcribe the audio
    text = r.recognize_google(audio)
    print("You said:", text)

    # Write the text to the file
    with open(file_name, "w") as f:
        f.write(text)

    # Translate the text using deep_translator
    translator = GoogleTranslator(source='auto', target='en')  # Detect source language automatically
    translation = translator.translate(text)
    print("Translation:", translation)

except sr.UnknownValueError:
    print("Could not understand audio")
except sr.RequestError as e:
    print(f"Could not request results from Google Speech Recognition service; {e}")
