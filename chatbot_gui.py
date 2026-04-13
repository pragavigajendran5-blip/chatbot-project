import tkinter as tk
import datetime

def send():
    user = entry.get().lower()
    chat.insert(tk.END, "You: " + user + "\n")

    if "hello" in user or "hi" in user:
        bot = "Hi there!"
    elif "how are you" in user:
        bot = "I'm doing great! How about you?"
    elif "your name" in user or "who are you" in user:
        bot = "I'm your AI chatbot."
    elif "time" in user:
        bot = datetime.datetime.now().strftime("%H:%M:%S")
    elif "bye" in user:
        bot = "Goodbye!"
    else:
        bot = "Sorry, I don't understand."

    chat.insert(tk.END, "Chatbot: " + bot + "\n\n")
    entry.delete(0, tk.END)

# Create the main window
root = tk.Tk()
root.title("AI Chatbot")
root.geometry("400x500")
root.configure(bg="#2c3e50")

# Create the chat area
chat = tk.Text(root, bg="#ecf0f1", fg="black", font=("Arial", 12))
chat.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Create input field
entry = tk.Entry(root, font=("Arial", 12))
entry.pack(padx=10, pady=5, fill=tk.X)

# Create Send button
send_btn = tk.Button(root, text="Send", bg="#3498db", fg="white", command=send)
send_btn.pack(pady=5)

# Bind Enter key to send
root.bind("<Return>", lambda event: send())

# Start the GUI event loop
root.mainloop()