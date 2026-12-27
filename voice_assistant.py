import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize voice engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        speak("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(source, timeout=5)
            command = recognizer.recognize_google(audio)
            print("You:", command)
            return command.lower()

        except sr.UnknownValueError:
            speak("Sorry, I did not understand. Please repeat.")
            return ""

        except sr.RequestError:
            speak("Speech service is unavailable. Check your internet.")
            return ""

        except sr.WaitTimeoutError:
            speak("I did not hear anything. Please try again.")
            return ""

def run_assistant():
    speak("Hello! I am your voice assistant. How can I help you?")

    while True:
        command = listen()

        if not command:
            continue

        elif "hello" in command or "hi" in command:
            speak("Hello! Nice to meet you.")

        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak("The current time is " + current_time)

        elif "date" in command:
            current_date = datetime.datetime.now().strftime("%d %B %Y")
            speak("Today's date is " + current_date)

        elif "search" in command:
            speak("What topic should I search?")
            topic = listen()

            if topic:
                webbrowser.open(
                    "https://www.google.com/search?q=" + topic.replace(" ", "+")
                )
                speak("Here are the search results for " + topic)

        elif "stop" in command or "exit" in command or "bye" in command:
            speak("Goodbye! Have a nice day.")
            break

        else:
            speak("Sorry, I don't know that command yet.")

if __name__ == "__main__":
    run_assistant()