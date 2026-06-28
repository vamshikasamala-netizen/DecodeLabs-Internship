import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

window = tk.Tk()

question_count = 0

window.title("DecodeLabs AI Chatbot")

window.geometry("1500x900")

window.resizable(False, False)

window.configure(bg="#2C3E50")

title = tk.Label(
    window,
    text="🤖 DecodeLabs AI Chatbot",
    font=("Arial",22,"bold"),
    bg="#2C3E50",
    fg="white"
)

title.pack(pady=20)
chat_area = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    width=75,
    height=20,
    font=("Segoe UI", 11),
    bg="#ECF0F1",
    fg="black",
    padx=10,
    pady=10
)


chat_area.pack(padx=20,pady=10)
chat_area.tag_config("user", foreground="green")
chat_area.tag_config("bot", foreground="blue")
chat_area.config(state="disabled")
chat_area.config(state="normal")
chat_area.insert(
    tk.END,
    "🤖 Bot: Welcome to DecodeLabs AI Chatbot!\n",
    "bot"
)

chat_area.insert(
    tk.END,
    "🤖 Bot: Type 'help' to see available commands.\n\n",
    "bot"
)
chat_area.config(state="disabled")
input_frame = tk.Frame(window, bg="#2C3E50")
input_frame.pack(pady=10)
# User input box
user_input = tk.Entry(
    input_frame,
    font=("Segoe UI",12),
    width=40
)

user_input.pack(side=tk.LEFT, padx=10)

def send_message():

    # Get the message
    user_message = user_input.get()

    if user_message == "":
        return

    # Show user's message
    chat_area.config(state="normal")
    chat_area.insert(
        tk.END,
        "👤 You: " + user_message + "\n",
        "user"
    )

    # Convert to lowercase
    message = user_message.lower()

    # Rule-based chatbot
    if message in ["hello", "hi", "hey"]:
        bot_reply = f"Hello! 👋 How can I help you today?"
        
    elif message == "how are you":
        bot_reply = "I'm doing great! Thanks for asking. 😊"

    elif message == "your name":
        bot_reply = "I'm the DecodeLabs Rule-Based AI Chatbot."
        
    elif message == "creator":
        bot_reply = "I was created by Vamshika using Python and Tkinter."

    elif message == "python":
        bot_reply = "Python is a powerful programming language widely used for AI."

    elif message == "ai":
        bot_reply = "Artificial Intelligence enables machines to perform tasks that normally require human intelligence."

    elif message == "machine learning":
        bot_reply = "Machine Learning is a branch of AI where computers learn from data."

    elif message == "deep learning":
        bot_reply = "Deep Learning uses neural networks to solve complex problems."
        
    elif message == "date":
        bot_reply = datetime.now().strftime("Today's date is %d-%m-%Y")

    elif message == "time":
        bot_reply = datetime.now().strftime("Current time is %I:%M %p")    

    elif message == "thank you":
        bot_reply = "You're welcome! 😊"

    elif message == "bye":
        bot_reply = "Goodbye! Have a wonderful day! 👋"
        
    elif message == "exit":
        bot_reply = "Closing chatbot..."
        chat_area.insert(tk.END, "🤖 Bot: Closing chatbot...\n", "bot")
        window.after(1000, window.destroy)

    elif message == "help":
        bot_reply = (
            "Available Commands:\n"
            "- hello\n"
            "- how are you\n"
            "- ai\n"
            "- python\n"
            "- machine learning\n"
            "- deep learning\n"
            "- thank you\n"
            "- bye"
        )

    else:
        bot_reply = "Sorry, I don't understand that. Type 'help' to see available commands."
        
    global question_count

    question_count += 1
    
    # Show bot reply
    chat_area.insert(
        tk.END,
        "🤖 Bot: " + bot_reply + "\n\n",
        "bot"
    )

    # Disable chat area again
    chat_area.config(state="disabled")
   
    # Scroll to bottom
    chat_area.see(tk.END)

    # Clear input box
    user_input.delete(0, tk.END)


    # Create Send Button
send_button = tk.Button(
    input_frame,
    text="Send",
    font=("Segoe UI",11,"bold"),
    bg="#3498DB",
    fg="white",
    activebackground="#2980B9",
    activeforeground="white",
    width=10,
    command=send_message
)

send_button.pack(side=tk.LEFT)
user_input.bind("<Return>", lambda event: send_message())

from tkinter import messagebox

def save_chat():

    text = chat_area.get("1.0", tk.END)

    with open("chat_history.txt", "w", encoding="utf-8") as file:
        file.write(text)

    messagebox.showinfo("Saved", "Chat history saved successfully!")

        
save_button = tk.Button(
    input_frame,
    text="Save",
    command=save_chat,
    bg="green",
    fg="white"
)
save_button.pack(side=tk.LEFT, padx=5)

def clear_chat():

    chat_area.config(state="normal")
    chat_area.delete("1.0", tk.END)
    chat_area.config(state="disabled")

clear_button = tk.Button(
    input_frame,
    text="Clear",
    command=clear_chat,
    bg="red",
    fg="white"
)

clear_button.pack(side=tk.LEFT, padx=5)

window.mainloop()
