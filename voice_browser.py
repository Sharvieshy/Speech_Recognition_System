import speech_recognition as sr
import pyttsx3
import webbrowser

if __name__ == "__main__":   

    
    path = "c:/program files (x86)/Microsoft/Edge/Application/msedge.exe %s"

    recognizer = sr.Recognizer()  
    engine = pyttsx3.init()


    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)  
        print('Please say something to open...')
        engine.say("Please say something to open")
        engine.runAndWait()

        audio = recognizer.listen(source)
        print('Processing your request...')

        try:
            destination = recognizer.recognize_google(audio)
            print('You asked to open: ' + destination)
            
            engine.say(f"Opening {destination}")
            engine.runAndWait()

            if "." in destination:
                if not destination.startswith(("http://", "https://")):
                    destination = "https://" + destination.replace(" ", "")
            else:
                destination = "https://www.google.com/search?q=" + destination.replace(" ", "+")

            webbrowser.get(path).open(destination)

        except Exception as e:
            print("Error: " + str(e))
            engine.say("Sorry, I could not understand. Please try again.")
            engine.runAndWait()