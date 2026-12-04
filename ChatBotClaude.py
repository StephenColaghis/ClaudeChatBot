import threading

import customtkinter as ctk
import anthropic
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

window = ctk.CTk()

window.title("ChatBot")
window.geometry("700x600")

client = anthropic.Anthropic()

MODEL = "claude-haiku-5-5"
SYSTEM = "Είσαι ένας φιλικός βοηθός. Απαντάς στα ελληνικά, σύντομα, με απλό λεξιλόγιο και απλή σύνταξη."
messages = []
def add(text, tag=None):
    chat.insert("end", text, tag)
    chat.see("end")
    chat.tag_config("user", foreground="#2e9e6a")
    chat.tag_config("bot", foreground="#d08a00")

def send():
    question = usertype.get()
    usertype.delete(0, 'end')
    add(f'You: {question}\n\n', 'user')
    add('AI: ', 'bot')
    messages.append({'role': 'user', 'content': question})
    send_btn.configure(state='disabled', fg_color='grey', text='...')
    threading.Thread(target=stream(),args=SYSTEM, daemon=True).start()

def stream():
    with client.messages.stream(model=MODEL, max_tokens=1024, system=SYSTEM, messages=messages) as s:
        for text in s.text_stream:
            window.after(0, add, text)
        answer = s.get_final_text()
    messages.append({'role': 'assistant', 'content':answer})
    window.after(0, finish)

def finish():
    add('\n\n')
    send_btn.configure(state='enabled', fg_color='blue', text='✉')

def cleartxt():
    chat.delete(0.0, 'end')


title = ctk.CTkLabel(window, font=('Arial', 40), text='AI Chatbot🤖')
title.pack(pady=10)
chat = ctk.CTkTextbox(window, width=620, height=450, wrap="word", font=("Arial", 20))
chat.pack(pady=10)
usertype = ctk.CTkEntry(window, width=400,height=40, placeholder_text='Write Question...', font=('Arial',15))
usertype.place(x=45, y=530)
send_btn = ctk.CTkButton(window, width=50,height=40, text='✉', font=('Arial', 30), command=send, fg_color='blue')
send_btn.place(x=455, y=530)
clear_btn = ctk.CTkButton(window, width=50,height=40, text='🗑', font=('Arial', 30), fg_color='grey', command=cleartxt)
clear_btn.place(x=510, y=530)
window.bind('<Return>', lambda event:send_btn.invoke())
window.resizable(width=False, height=False)
window.mainloop()