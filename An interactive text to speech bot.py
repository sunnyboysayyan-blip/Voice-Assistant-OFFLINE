import speech_recognition as sr 
import pyttsx3 
from googletrans import Translator 

def speak(text, language="en"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')

    if language == "en":
        engine.setProperty('voice', voices[0].id)
    else:
        engine.setProperty('voice', voices[1].id)

        engine.say(text)
        engine.runAndWait()

def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("???? Please speak in English.")
        audio = recognizer.listen(source)

    try:
        print("??? Recognizing speech....")
        text = recognizer.recognize_google(audio, language="en-US")
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("X Could not understand the Audio...")
    except sr.RequestError as e:
        print(f"X API Error: {e}")
    return ""

def translate_text(text, target_language="es"):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print(f"???? Translated text: {translation.text}")
    return translation.text

def display_language_options():
    print(" Available translation languages:")
    print("1. Urdu (ur)")
    print("2. French (fr)")
    print("3. English (en)")
    print("4. Hindi (hi)")
    print("5. Punjabi (pa)")
    print("6. Spanish (es)")
    print("7. German (gr)")
    print("8. Japanese (ja) ")

    choice = input("Please select the target language number (1-8): ")
    language_dict = {
        "1": "ur",
        "2": "fr",
        "3": "en",
        "4": "hi",
        "5": "pa",
        "6": "es",
        "7": "de",
        "8": "ja"
    }
    return language_dict.get(choice, "es") 

def main():
    target_language = display_language_options()
    original_text = speech_to_text()
    if original_text:
        translated_text = translate_text(original_text, target_language=target_language)

        speak(translated_text, language="en")

        print("TRANSLATION SPOKEN OUT!!")

if __name__ == "__main__":
    main()