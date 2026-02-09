import tkinter as tk
from tkinter import messagebox
import json
import os
from datetime import datetime
import matplotlib.pyplot as plt

DATA_FILE = "mood_data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"logs": []}
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def detect_stress(text):
    stress_words = ["tired", "sad", "angry", "anxious", "stress", "pressure", "lonely"]
    score = sum(word in text.lower() for word in stress_words)

    if score >= 3:
        return "High Stress 😟"
    elif score == 2:
        return "Moderate Stress 😐"
    else:
        return "Low Stress 😊"


class MindPulseAI:
    def __init__(self, root):
        self.root = root
        self.root.title("MindPulse AI – Mood Tracker")
        self.root.geometry("800x600")
        self.root.configure(bg="#f4f6ff")

        self.data = load_data()

        tk.Label(
            root,
            text="MindPulse AI",
            font=("Arial", 24, "bold"),
            bg="#f4f6ff"
        ).pack(pady=15)

        tk.Label(
            root,
            text="Track your mood and detect stress patterns daily",
            font=("Arial", 12),
            bg="#f4f6ff"
        ).pack()

        tk.Label(root, text="How are you feeling today?", font=("Arial", 12), bg="#f4f6ff").pack(pady=10)

        self.entry = tk.Text(root, height=5, width=70)
        self.entry.pack()

        tk.Button(
            root,
            text=" Save Mood Entry",
            font=("Arial", 12),
            bg="#007bff",
            fg="white",
            command=self.save_entry
        ).pack(pady=15)

        tk.Button(
            root,
            text=" View Mood Analytics",
            font=("Arial", 12),
            bg="#28a745",
            fg="white",
            command=self.show_graph
        ).pack(pady=10)

        self.history_box = tk.Listbox(root, width=95, height=10)
        self.history_box.pack(pady=15)

        self.load_history()

    def save_entry(self):
        mood_text = self.entry.get("1.0", tk.END).strip()

        if not mood_text:
            return messagebox.showwarning("Empty", "Please write something about your mood.")

        stress_level = detect_stress(mood_text)

        log = {
            "date": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "mood": mood_text,
            "stress": stress_level
        }

        self.data["logs"].append(log)
        save_data(self.data)

        messagebox.showinfo("Saved", f"Entry stored!\nStress Level: {stress_level}")

        self.entry.delete("1.0", tk.END)
        self.load_history()

    def load_history(self):
        self.history_box.delete(0, tk.END)

        for log in reversed(self.data["logs"][-8:]):
            self.history_box.insert(
                tk.END,
                f"{log['date']} | Stress: {log['stress']}"
            )

    def show_graph(self):
        if len(self.data["logs"]) == 0:
            return messagebox.showinfo("No Data", "No mood logs available yet.")

        stress_map = {
            "Low Stress 😊": 1,
            "Moderate Stress 😐": 2,
            "High Stress 😟": 3
        }

        values = [stress_map[l["stress"]] for l in self.data["logs"]]
        days = list(range(1, len(values) + 1))

        plt.plot(days, values, marker="o")
        plt.title("MindPulse AI – Stress Level Over Time")
        plt.xlabel("Entries")
        plt.ylabel("Stress Level (1=Low, 3=High)")
        plt.show()


if __name__ == "__main__":
    root = tk.Tk()
    app = MindPulseAI(root)
    root.mainloop()
