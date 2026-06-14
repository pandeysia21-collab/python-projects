import pyttsx3
from datetime import datetime
engine = pyttsx3.init()
def speak(text):
    engine = pyttsx3.init("sapi5")
    print("AI BOT:",text)
    engine.say(text)
    engine.runAndWait()
    
print("\033[93m OLIVER: HELLO! I AM PYTHON ASSISTANT\033[0m.type 'exit' to end \n")

while True:
    user_input = input("👤YOU: ").lower()
    if "hello" in user_input or "hii" in user_input:
        speak(" Hello! i am oliver.How may i assist you today")
    elif "how are you" in user_input:
        speak("I am just code but i feel awesome helping you")
    elif "name" in user_input:
        speak("I am oliver you python AI assistant")
    elif "time" in user_input:
        current_time = datetime.now().strftime("%H:%M:%S")
        speak(current_time)
    elif "calculate" in user_input:
        try:
            result = eval(user_input.replace("calculate", ""))
            speak(f"This is result {result}")
        except:
            speak("I couldn't understand the calculation")
    elif "exit" in user_input:
        speak("Goodbye")
        break       