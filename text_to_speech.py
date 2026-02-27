import pyttsx3
engine = pyttsx3.init()
engine.setProperty('rate', 150)
text = "Hello Preeti! You're doing amazing in your python journey."
engine.say(text)
engine.runAndWait()


