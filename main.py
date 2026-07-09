"""
Simple FAQ Chatbot - Keyword Matching Version
Uses: json (to load FAQ data), tkinter (chat UI)
Matching method: keyword overlap (no difflib, no TF-IDF)
"""

import json
import tkinter as tk

# ---------- Step 1: Load FAQ data from JSON file ----------
with open("college_faq.json", "r") as file:
    faq_data = json.load(file)

# Common filler words we want to ignore while matching (they don't carry real meaning)
stopwords = {
    "is", "are", "the", "a", "an", "of", "in", "on", "for", "to", "what",
    "how", "do", "does", "i", "can", "my", "this", "that", "there", "any"
}


# ---------- Step 2: Break a sentence into meaningful keywords ----------
def get_keywords(sentence):
    words = sentence.lower().split()
    # Keep only words that are NOT stopwords
    keywords = [word.strip("?.,!") for word in words if word not in stopwords]
    return set(keywords)


# ---------- Step 3 & 4: Compare user's keywords with each FAQ's keywords, find best match ----------
def get_answer(user_question):
    user_keywords = get_keywords(user_question)

    best_score = 0
    best_answer = None

    for item in faq_data:
        faq_keywords = get_keywords(item["question"])
        # Count how many keywords overlap between user question and this FAQ question
        overlap = user_keywords.intersection(faq_keywords)
        score = len(overlap)

        if score > best_score:
            best_score = score
            best_answer = item["answer"]

    if best_answer and best_score > 0:
        return best_answer
    else:
        return "Sorry, I don't have an answer for that. Please contact the college office."


# ---------- Step 5: Function that runs when user sends a message ----------
def send_message():
    user_text = entry_box.get()
    if user_text.strip() == "":
        return

    chat_area.insert(tk.END, "You: " + user_text + "\n", "user_tag")

    bot_reply = get_answer(user_text)
    chat_area.insert(tk.END, "Bot: " + bot_reply + "\n\n", "bot_tag")

    entry_box.delete(0, tk.END)
    chat_area.see(tk.END)


# ---------- Build the chat window (UI) ----------
window = tk.Tk()
window.title("College FAQ Chatbot - Keyword Matching")
window.geometry("500x550")
window.configure(bg="#1a1a2e")

title_label = tk.Label(window, text="College FAQ Chatbot", bg="#1a1a2e", fg="#e94560",
                        font=("Segoe UI", 16, "bold"))
title_label.pack(pady=10)

chat_area = tk.Text(window, wrap=tk.WORD, bg="#16213e", fg="white",
                     font=("Segoe UI", 11), insertbackground="white",
                     relief=tk.FLAT, padx=10, pady=10)
chat_area.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

chat_area.tag_config("user_tag", foreground="#4cc9f0")
chat_area.tag_config("bot_tag", foreground="#f8f8f8")

hint_label = tk.Label(window, text="Tip: type keywords or full questions, e.g. 'fee structure' or 'What are the college timings?'",
                       bg="#1a1a2e", fg="#8892b0", font=("Segoe UI", 8))
hint_label.pack(pady=(0, 2))

bottom_frame = tk.Frame(window, bg="#1a1a2e")
bottom_frame.pack(padx=10, pady=10, fill=tk.X)

entry_box = tk.Entry(bottom_frame, bg="#0f3460", fg="white",
                      font=("Segoe UI", 11), insertbackground="white",
                      relief=tk.FLAT)
entry_box.pack(padx=(0, 10), pady=5, fill=tk.X, side=tk.LEFT, expand=True, ipady=6)
entry_box.bind("<Return>", lambda event: send_message())

send_button = tk.Button(bottom_frame, text="Send", command=send_message,
                         bg="#e94560", fg="white", font=("Segoe UI", 10, "bold"),
                         relief=tk.FLAT, padx=15, pady=6, cursor="hand2")
send_button.pack(side=tk.RIGHT)

window.mainloop()
