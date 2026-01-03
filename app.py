import tkinter as tk
from tkinter import messagebox, simpledialog
import os

# ================== Helper Functions ==================

def read_users():
    users = {}
    if os.path.exists("users.txt"):
        with open("users.txt", "r") as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) == 2:
                    users[parts[0]] = parts[1]
    return users

def save_report(name, score, weak_topics):
    with open("report.txt", "a") as f:
        f.write("\n============================\n")
        f.write(f"Candidate: {name}\n")
        f.write(f"Score: {score}\n")
        if weak_topics:
            f.write("Weak Topics:\n")
            for topic in weak_topics:
                f.write(f"- {topic}\n")
        else:
            f.write("Weak Topics: None\n")

def save_score(name, score):
    with open("scores.txt", "a") as f:
        f.write(f"{name} {score}\n")

# ================== Login Window ==================

def login_window():
    def check_login():
        user = username_entry.get()
        pwd = password_entry.get()
        users = read_users()

        if user in users and users[user] == pwd:
            messagebox.showinfo("Login", "Login Successful!")
            root.destroy()
            main_menu_window()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")

    root = tk.Tk()
    root.title("ICIPA Login")
    root.geometry("300x180")

    tk.Label(root, text="ICIPA LOGIN", font=("Arial", 12, "bold")).pack(pady=10)

    tk.Label(root, text="Username").pack()
    username_entry = tk.Entry(root)
    username_entry.pack()

    tk.Label(root, text="Password").pack()
    password_entry = tk.Entry(root, show="*")
    password_entry.pack()

    tk.Button(root, text="Login", width=15, command=check_login).pack(pady=10)

    root.mainloop()

# ================== Main Menu ==================

def main_menu_window():

    def analyze_performance():
        name = simpledialog.askstring("Candidate Name", "Enter Candidate Name:")
        if not name:
            return

        questions = [
            ("Array Question", "Arrays"),
            ("DP Question", "Dynamic Programming"),
            ("Graph Question", "Graphs")
        ]

        score = 0
        weak_topics = []

        for q, topic in questions:
            ans = simpledialog.askstring(
                "Interview Question",
                f"{q}\n(Type: correct / wrong)"
            )
            if ans and ans.lower() == "correct":
                score += 1
            else:
                weak_topics.append(topic)

        save_report(name, score, weak_topics)
        save_score(name, score)

        messagebox.showinfo(
            "Result",
            f"Candidate: {name}\nScore: {score}\nWeak Topics: {', '.join(set(weak_topics)) if weak_topics else 'None'}"
        )

    def view_report():
        if os.path.exists("report.txt"):
            with open("report.txt", "r") as f:
                content = f.read()
        else:
            content = "No reports available."

        win = tk.Toplevel()
        win.title("Reports")

        text = tk.Text(win, width=60, height=20)
        text.pack()
        text.insert(tk.END, content)
        text.config(state="disabled")

    def view_ranking():
        if not os.path.exists("scores.txt"):
            messagebox.showinfo("Ranking", "No scores available.")
            return

        scores = []
        with open("scores.txt", "r") as f:
            for line in f:
                name, score = line.strip().split()
                scores.append((name, int(score)))

        scores.sort(key=lambda x: x[1], reverse=True)

        win = tk.Toplevel()
        win.title("Ranking")

        text = tk.Text(win, width=40, height=20)
        text.pack()

        for i, (name, score) in enumerate(scores, start=1):
            text.insert(tk.END, f"{i}. {name} - {score}\n")

        text.config(state="disabled")

    root = tk.Tk()
    root.title("ICIPA - Main Menu")
    root.geometry("350x250")

    tk.Label(root, text="ICIPA MAIN MENU", font=("Arial", 12, "bold")).pack(pady=10)

    tk.Button(root, text="Analyze Interview Performance", width=30, command=analyze_performance).pack(pady=5)
    tk.Button(root, text="View Reports", width=30, command=view_report).pack(pady=5)
    tk.Button(root, text="View Ranking", width=30, command=view_ranking).pack(pady=5)
    tk.Button(root, text="Exit", width=30, command=root.destroy).pack(pady=10)

    root.mainloop()

# ================== Run App ==================

if __name__ == "__main__":
    login_window()
