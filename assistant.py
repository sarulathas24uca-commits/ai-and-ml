import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize voice engine
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def wish_me():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning")
    elif hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")
    speak("I am your simple AI assistant. How can I help you?")

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio)
        print("You said:", query)
    except:
        print("Sorry, I didn't catch that.")
        return "none"

    return query.lower()

if __name__ == "__main__":
    wish_me()

    while True:
        query = take_command()

        if query == "none":
            continue

        if "time" in query:
            time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {time}")

        elif "date" in query:
            date = datetime.datetime.now().strftime("%Y-%m-%d")
            speak(f"Today's date is {date}")

        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "hello" in query or "hi" in query:
            speak("Hello! How can I help you?")

        elif "exit" in query or "stop" in query:
            speak("Goodbye!")
            break

        else:
            speak("I don't understand that command yet.")