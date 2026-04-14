import tkinter as tk
import requests
import speech_recognition as sr
import pyttsx3
import threading

engine = pyttsx3.init()
recognizer = sr.Recognizer()

# Speak function
def speak(text):
    def run():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=run).start()

# AI response function
def get_ai_response(user_input):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": f"Tum Yodha AI assistant ho. Hinglish me short jawab do.\nUser: {user_input}\nYodha:",
                "stream": False
            },
            timeout=60
        )
        return response.json().get("response", "No response")
    except Exception as e:
        return "Error: " + str(e)

# Safe UI update
def update_chat(text):
    chat_box.insert(tk.END, text + "\n")
    chat_box.see(tk.END)

# Send message
def send_message():
    user_input = entry.get().strip()
    if not user_input:
        return

    entry.delete(0, tk.END)
    update_chat("You: " + user_input)
    update_chat("Yodha: typing...")

    def process():
        reply = get_ai_response(user_input)

        # remove "typing..."
        chat_box.delete("end-2l", "end-1l")

        update_chat("Yodha: " + reply)
        speak(reply)

    threading.Thread(target=process).start()

# Voice input
def voice_input():
    update_chat("🎤 Listening...")

    def listen():
        try:
            with sr.Microphone() as source:
                audio = recognizer.listen(source)
                user_input = recognizer.recognize_google(audio)

                root.after(0, lambda: update_chat("You (voice): " + user_input))
                root.after(0, lambda: update_chat("Yodha: typing..."))

                def process():
                    reply = get_ai_response(user_input)

                    chat_box.delete("end-2l", "end-1l")
                    root.after(0, lambda: update_chat("Yodha: " + reply))
                    speak(reply)

                threading.Thread(target=process).start()

        except:
            root.after(0, lambda: update_chat("❌ Voice samajh nahi aaya"))

    threading.Thread(target=listen).start()

# GUI
root = tk.Tk()
root.title("Yodha AI 🤖")
root.geometry("500x600")

chat_box = tk.Text(root)
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(root)
entry.pack(padx=10, pady=10, fill=tk.X)

frame = tk.Frame(root)
frame.pack()

send_btn = tk.Button(frame, text="Send", command=send_message)
send_btn.pack(side=tk.LEFT, padx=5)

voice_btn = tk.Button(frame, text="🎤 Speak", command=voice_input)
voice_btn.pack(side=tk.LEFT, padx=5)

entry.bind("<Return>", lambda event: send_message())

root.mainloop()
import speech_recognition as sr

def wake_word_listener():
    r = sr.Recognizer()

    while True:
        with sr.Microphone() as source:
            print("Listening for wake word...")
            audio = r.listen(source)

            try:
                text = r.recognize_google(audio).lower()

                if "hey yodha" in text:
                    print("Wake word detected!")
                    voice_input()   # 👈 existing function call

            except:
                pass



import threading

threading.Thread(target=wake_word_listener, daemon=True).start()