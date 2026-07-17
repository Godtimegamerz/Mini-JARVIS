from voice.speak import speak

class Jarvis:
    def start(self):
        speak("Hello! I am Jarvis.")

        while True:
            command = input("You: ")

            if command.lower() == "exit":
                speak("Goodbye!")
                break

            speak(f"I heard you say {command}")