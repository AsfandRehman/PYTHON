import speech_recognition as sr  # for speech recognition
import webbrowser #opens web pages
import pyttsx3 # for text to speech
import musicLibrary # for music library
import requests # for news api
from openai import OpenAI # for openai api
from gtts import gTTS # for text to speech using gTTS
import pygame # for playing audio files
import os # for file operations

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "08bd796f15f24bb9b7785c12df2fc523"

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3')
    # Initialize the mixer
    pygame.mixer.init()

    # Load the mp3 file
    pygame.mixer.music.load("temp.mp3")  # Replace with your MP3 file path

    # Play the file
    pygame.mixer.music.play()

    # Wait while music plays (adjust the sleep time to match your song length or loop until it's done)
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)  # Check every 10 milliseconds

    pygame.mixer.music.unload()
    os.remove("temp.mp3")  # Clean up the temporary file

def aiprocess(command):
    client = OpenAI(
    api_key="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",
    )

    completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {
            "role": "system",
            "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud."
        },
        {
            "role": "user",
            "content": command,
        }
    ]
    )

    return completion.choices[0].message.content

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://www.google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://www.youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://www.linkedin.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://www.facebook.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
        if r.status_code == 200:
            data = r.json()
            articles = data.get('articles', [])
            for article in articles:
                speak(article['title'])

    else:
        # let openai handle the request 
        output = aiprocess(c)
        speak(output)
    
    
        

if __name__ == "__main__":
    speak("Initializing voice assistant...")
    while True:
        # listen for the wake word jarvis 
        # obtain audio from the microphone
        r = sr.Recognizer()
        
        
        # recognize audio by google
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("Yes Sir")
                # listen for command 
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source, phrase_time_limit=5)
                    command = r.recognize_google(audio)

                    processCommand(command)
                
        except Exception as e:
            print(f"Could not request results; {e}")
            

