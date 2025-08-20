import pyttsx3
engine = pyttsx3.init()
engine.say("hello brother do you know me?")
engine.runAndWait()


import os

# specify path or leave empty for current directory
path = "/"
entries = os.listdir(path)

for name in entries:
    print(name)
