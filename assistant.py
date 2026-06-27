import speech_recognition as sr
import pyttsx3
import requests
from bs4 import BeautifulSoup
import datetime
import time
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  
engine.setProperty('rate', 170)             

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.pause_threshold = 1.0
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        return query.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Could you repeat it?")
        return "none"
    except sr.RequestError:
        speak("Sorry, my speech service is down.")
        return "none"
def get_weather(city):
    api_key = "6ed122869bc640e2a10213512262706" 
    url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=no"
    try:
        response = requests.get(url).json()
        if "error" in response:
            return "I couldn't find that city."        
        temp = response['current']['temp_c']
        condition = response['current']['condition']['text']
        return f"The current temperature in {city} is {temp}°C with {condition}."
    except Exception:
        return "I'm having trouble connecting to the weather service right now."
def get_news():
    try:
        url = "https://www.bbc.com/news"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        headlines = soup.find_all('h2', data_testid="card-headline")       
        if not headlines:
            headlines = soup.find_all('h3') # Fallback            
        news_list = [h.text.strip() for h in headlines[:3]]
        return "Here are the top headlines: " + ". ".join(news_list)
    except Exception as e:
        return "I couldn't fetch the news at the moment."
def main():
    speak("Hello! I am your personal assistant. How can I help you today?")    
    while True:
        query = listen()        
        if "none" in query:
            continue
        if "weather in" in query:
            # Extracts the city name after "weather in"
            city = query.split("weather in")[-1].strip()
            speak("Checking the weather...")
            weather_update = get_weather(city)
            speak(weather_update)
        elif "news" in query or "headlines" in query:
            speak("Fetching today's top stories...")
            news_update = get_news()
            speak(news_update)
        elif "remind me to" in query:
            try:
                reminder_task = query.split("remind me to")[-1].split("in")[0].strip()
                time_phrase = query.split("in")[-1].strip()
                if "second" in time_phrase:
                    seconds = int([int(s) for s in time_phrase.split() if s.isdigit()][0])
                    speak(f"Got it. I will remind you to {reminder_task} in {seconds} seconds.")
                    time.sleep(seconds)
                    speak(f"🔴 REMINDER: You need to {reminder_task}!")
                else:
                    speak("Sorry, I can currently only handle reminders set in seconds.")
            except Exception:
                speak("I couldn't quite grasp the reminder duration. Please try saying: remind me to stretch in 5 seconds.")
        elif "time" in query:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}.")
        elif "goodbye" in query or "exit" in query or "stop" in query:
            speak("Goodbye! Have a wonderful day.")
            break        
        else:
            speak("I heard you, but I don't know how to handle that request yet.")

if __name__ == "__main__":
    main()