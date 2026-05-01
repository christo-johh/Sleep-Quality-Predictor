import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
history = []
def predict():
    try:
        s = 0
        vals = [
            (float(sd.get()), [(7, 3), (6, 2), (5, 1)]),
            (ex.get(), {"None": 3, "Low": 2, "Moderate": 1}),
            (int(exd.get()), [(45, 3), (30, 2), (15, 1)]),
            (120 - int(st.get()), [(90, 3), (60, 2), (0, 1)]),
            (10 - int(sl.get()), [(7, 3), (5, 2), (3, 1)]),
            (mb.get(), {"Happy": 3, "Neutral": 2, "Sad": 1}),
        ]

        for v, r in vals:
            if isinstance(r, dict):
                s += r.get(v, 0)
            else:
                for limit, pts in r:
                    if v >= limit:
                        s += pts
                        break

        s += 3 if si.get() == "No" else 0
        if s >= 18:
            q, tip = "Good", "Your sleep habits are healthy. Keep maintaining them."
        elif s >= 12:
            q, tip = "Average", "Try reducing screen time and stress before bed."
        else:
            q, tip = "Poor", "Improve sleep duration, reduce caffeine, and increase exercise."

        res.set(f"Predicted Sleep Quality: {q}")
        sc.set(f"Sleep Score: {s}")
        sug.set(f"Suggestion: {tip}")
        history.append((datetime.now().strftime("%Y-%m-%d %H:%M"), q, s))
        box.delete(0, tk.END)
        for t, q1, s1 in history[-10:]:
            box.insert(tk.END, f"{t} | {q1} | Score: {s1}")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values.")

def reset():
    for v, d in [(sd, ""), (exd, ""), (st, ""), (sl, "")]:
        v.set(d)
    ex.set("Low"); mb.set("Neutral"); si.set("No")
    res.set("Predicted Sleep Quality: --")
    sc.set("Sleep Score: --")
    sug.set("Suggestion: --")

root = tk.Tk()
root.title("Sleep Quality Predictor")
root.geometry("800x720")
root.resizable(False, False)
root.configure(bg="#eaf0ff")

style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background="#eaf0ff", font=("Roboto", 11))
style.configure("Title.TLabel", font=("Roboto", 24, "bold"), background="#eaf0ff", foreground="#2b2d42")
style.configure("Sub.TLabel", font=("Roboto", 11), background="#eaf0ff", foreground="#4a4e69")
style.configure("TButton", font=("Roboto", 11, "bold"), padding=8)
style.configure("TFrame", background="#eaf0ff")

main = ttk.Frame(root, padding=20)
main.pack(fill="both", expand=True)

ttk.Label(main, text="Sleep Quality Predictor", style="Title.TLabel").grid(row=0, column=0, columnspan=2, pady=(0, 5))
ttk.Label(main, text="A smart way to monitor and improve your sleep", style="Sub.TLabel").grid(row=1, column=0, columnspan=2, pady=(0, 20))

left = ttk.Frame(main)
left.grid(row=2, column=0, sticky="nsew", padx=(0, 15))
right = ttk.Frame(main)
right.grid(row=2, column=1, sticky="nsew")
main.columnconfigure(0, weight=2)
main.columnconfigure(1, weight=1)

sd, exd, st, sl = tk.StringVar(), tk.StringVar(), tk.StringVar(), tk.StringVar()
ex, mb, si = tk.StringVar(value="Low"), tk.StringVar(value="Neutral"), tk.StringVar(value="No")
res, sc, sug = tk.StringVar(value="Predicted Sleep Quality: --"), tk.StringVar(value="Sleep Score: --"), tk.StringVar(value="Suggestion: --")

items = [
    ("Sleep Duration (hours)", ttk.Entry(left, textvariable=sd)),
    ("Exercise Duration (minutes)", ttk.Entry(left, textvariable=exd)),
    ("Screen Time Before Bed (minutes)", ttk.Entry(left, textvariable=st)),
    ("Stress Level (0-10)", ttk.Entry(left, textvariable=sl)),
    ("Caffeine Intake", ttk.Combobox(left, textvariable=ex, values=["None", "Low", "Moderate", "High"], state="readonly")),
    ("Mood Before Sleep", ttk.Combobox(left, textvariable=mb, values=["Happy", "Neutral", "Sad", "Anxious"], state="readonly")),
    ("Sleep Interruptions", ttk.Combobox(left, textvariable=si, values=["Yes", "No"], state="readonly")),
]

left.columnconfigure(1, weight=1)
for i, (t, w) in enumerate(items):
    ttk.Label(left, text=t).grid(row=i, column=0, sticky="w", pady=8, padx=5)
    w.grid(row=i, column=1, sticky="ew", pady=8, padx=5)

btns = ttk.Frame(left)
btns.grid(row=7, column=0, columnspan=2, pady=18)
ttk.Button(btns, text="Predict Sleep Quality", command=predict).grid(row=0, column=0, padx=8)
ttk.Button(btns, text="Reset Inputs", command=reset).grid(row=0, column=1, padx=8)

ttk.Label(left, textvariable=res, font=("Roboto", 13, "bold")).grid(row=8, column=0, columnspan=2, pady=(15, 5))
ttk.Label(left, textvariable=sc, font=("Roboto", 12)).grid(row=9, column=0, columnspan=2, pady=5)
ttk.Label(left, textvariable=sug, wraplength=440, justify="center").grid(row=10, column=0, columnspan=2, pady=8)

ttk.Label(right, text="Past Predictions", font=("Roboto", 13, "bold")).pack(anchor="w", pady=(0, 8))
box = tk.Listbox(right, height=24, width=30, bg="white", fg="black")
box.pack(fill="both", expand=True)

root.mainloop()