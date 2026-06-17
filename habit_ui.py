import json
import datetime
import tkinter as tk
from tkinter import ttk

# colours
BG_COLOR = "#1a1a2e"
ACCENT = "#7C3AED"
TEXT_COLOR = "#ffffff"
HOVER_COLOR = "#9D5FF0"

habits = [
    "Study",
    "Gym/Pushups",
    "Take Vitamins",
    "Journaling",
    "Bible study/Quiet time",
    "Record videos",
    "Post/edit"
]

def load_data():
    try:
        with open("habits_data.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def save_habits():
    today = str(datetime.date.today())
    data = load_data()

    completed = {}
    for habit, var in checkboxes.items():
        completed[habit] = var.get()

    data[today] = completed

    with open("habits_data.json", "w") as file:
        json.dump(data, file, indent=4)

    status_label.config(text="Saved! ✅")

def build_weekly_summary(frame):
    data = load_data()

    today = datetime.date.today()
    last_7_days = []

    for i in range(7):
        day = str(today - datetime.timedelta(days=i))
        last_7_days.append(day)

    title = tk.Label(
        frame,
        text="This Week's Progress",
        font=("Century Gothic", 16, "bold"),
        bg=BG_COLOR,
        fg=ACCENT
    )
    title.pack(pady=20)

    for habit in habits:
        count = 0
        total = 0
        for day in last_7_days:
            if day in data:
                total += 1
                if data[day].get(habit, False):
                    count += 1

        if count == total and total > 0:
            emoji = "✅"
        elif count == 0:
            emoji = "❌"
        else:
            emoji = "📈"

        row = tk.Frame(frame, bg=BG_COLOR)
        row.pack(fill="x", padx=40, pady=5)

        tk.Label(
            row,
            text=habit,
            font=("Century Gothic", 11),
            bg=BG_COLOR,
            fg=TEXT_COLOR,
            width=25,
            anchor="w"
        ).pack(side="left")

        tk.Label(
            row,
            text=f"{count}/{total} {emoji}",
            font=("Century Gothic", 11),
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(side="right")

# window setup
window = tk.Tk()
window.title("Joshua's Habit Tracker")
window.geometry("500x650")
window.configure(bg=BG_COLOR)

# style the tabs
style = ttk.Style()
style.theme_use("default")
style.configure("TNotebook", background=BG_COLOR, borderwidth=0)
style.configure("TNotebook.Tab",
    background=BG_COLOR,
    foreground=TEXT_COLOR,
    font=("Century Gothic", 11),
    padding=[20, 8]
)
style.map("TNotebook.Tab",
    background=[("selected", ACCENT)],
    foreground=[("selected", TEXT_COLOR)]
)

# create tabs
notebook = ttk.Notebook(window)
notebook.pack(fill="both", expand=True)

today_tab = tk.Frame(notebook, bg=BG_COLOR)
summary_tab = tk.Frame(notebook, bg=BG_COLOR)

notebook.add(today_tab, text="Today")
notebook.add(summary_tab, text="Weekly Summary")

# today tab content
title = tk.Label(
    today_tab,
    text="Joshua's Habit Tracker",
    font=("Century Gothic", 18, "bold"),
    bg=BG_COLOR,
    fg=ACCENT
)
title.pack(pady=20)

today_date = datetime.date.today().strftime("%A, %d %B %Y")
date_label = tk.Label(
    today_tab,
    text=today_date,
    font=("Century Gothic", 10),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)
date_label.pack()

divider = tk.Frame(today_tab, bg=ACCENT, height=2, width=300)
divider.pack(pady=15)

checkboxes = {}

for habit in habits:
    var = tk.BooleanVar()
    checkbox = tk.Checkbutton(
        today_tab,
        text=habit,
        variable=var,
        font=("Century Gothic", 11),
        bg=BG_COLOR,
        fg=TEXT_COLOR,
        selectcolor=ACCENT,
        activebackground=BG_COLOR,
        activeforeground=TEXT_COLOR
    )
    checkbox.pack(anchor="w", padx=60, pady=5)
    checkboxes[habit] = var

status_label = tk.Label(
    today_tab,
    text="",
    font=("Century Gothic", 11),
    bg=BG_COLOR,
    fg=ACCENT
)
status_label.pack(pady=10)

save_button = tk.Button(
    today_tab,
    text="Save Habits",
    command=save_habits,
    font=("Century Gothic", 12, "bold"),
    bg=ACCENT,
    fg=TEXT_COLOR,
    activebackground=HOVER_COLOR,
    relief="flat",
    padx=20,
    pady=8
)
save_button.pack(pady=5)

# build weekly summary tab
build_weekly_summary(summary_tab)

window.mainloop()
