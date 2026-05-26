import speech_recognition as sr

# Create recognizer
recognizer = sr.Recognizer()

# Open microphone
with sr.Microphone() as source:
    print("Speak something...")

    # Reduce background noise
    recognizer.adjust_for_ambient_noise(source)

    # Listen to audio
    audio = recognizer.listen(source)

try:
    # Convert speech to text
    text = recognizer.recognize_google(audio)

    print("You said:")
    print(text)

except sr.UnknownValueError:
    print("Sorry, could not understand audio.")

except sr.RequestError as e:
    print("API error:", e)