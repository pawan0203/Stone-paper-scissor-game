
import tkinter as tk
import random

APP_TITLE = "Stone • Paper • Scissors"

CHOICES = ["Stone", "Paper", "Scissor"]
RULES = {
    ("Stone", "Scissor"): "Stone smashes Scissor",
    ("Paper", "Stone"): "Paper wraps Stone",
    ("Scissor", "Paper"): "Scissor cuts Paper",
}

class SPSApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("520x420")
        self.root.resizable(False, False)

        self.user_score = 0
        self.comp_score = 0
        self.rounds = 0

        self._build_ui()

    def _build_ui(self):
        title = tk.Label(self.root, text=APP_TITLE, font=("Segoe UI", 18, "bold"))
        title.pack(pady=10)

        self.score_var = tk.StringVar(value="You 0 : 0 Computer")
        score_lbl = tk.Label(self.root, textvariable=self.score_var, font=("Segoe UI", 14))
        score_lbl.pack(pady=5)

        self.msg_var = tk.StringVar(value="Make your move!")
        msg_lbl = tk.Label(self.root, textvariable=self.msg_var, font=("Segoe UI", 12))
        msg_lbl.pack(pady=5)

        # Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=16)

        for i, label in enumerate(["Stone 🪨", "Paper 📄", "Scissor ✂️"]):
            tk.Button(
                btn_frame,
                text=label,
                width=14,
                height=2,
                command=lambda idx=i: self.play(idx),
                font=("Segoe UI", 11)
            ).grid(row=0, column=i, padx=8)

        # Choices display
        self.you_var = tk.StringVar(value="You chose: —")
        self.comp_var = tk.StringVar(value="Computer chose: —")

        tk.Label(self.root, textvariable=self.you_var, font=("Segoe UI", 12)).pack(pady=4)
        tk.Label(self.root, textvariable=self.comp_var, font=("Segoe UI", 12)).pack(pady=2)

        # Result banner
        self.result_var = tk.StringVar(value="")
        tk.Label(self.root, textvariable=self.result_var, font=("Segoe UI", 14, "bold")).pack(pady=12)

        # Control buttons
        ctrl = tk.Frame(self.root)
        ctrl.pack(pady=8)
        tk.Button(ctrl, text="Reset Scores", command=self.reset).grid(row=0, column=0, padx=6)
        tk.Button(ctrl, text="Quit", command=self.root.quit).grid(row=0, column=1, padx=6)

        # Footer
        tk.Label(self.root, text="Tip: Stone beats Scissor • Paper beats Stone • Scissor beats Paper",
                 font=("Segoe UI", 9)).pack(side=tk.BOTTOM, pady=10)

    def play(self, user_idx: int):
        user_choice = CHOICES[user_idx]
        comp_idx = random.randint(0, 2)
        comp_choice = CHOICES[comp_idx]

        self.you_var.set(f"You chose: {user_choice}")
        self.comp_var.set(f"Computer chose: {comp_choice}")

        if user_choice == comp_choice:
            self.result_var.set("It's a Draw 🤝")
            self.msg_var.set("Great minds think alike!")
        else:
            if (user_choice, comp_choice) in RULES:
                self.user_score += 1
                reason = RULES[(user_choice, comp_choice)]
                self.result_var.set(f"You Win 🎉 — {reason}")
            else:
                self.comp_score += 1
                reason = RULES[(comp_choice, user_choice)]
                self.result_var.set(f"Computer Wins 💻 — {reason}")

        self.rounds += 1
        self.score_var.set(f"You {self.user_score} : {self.comp_score} Computer")

    def reset(self):
        self.user_score = 0
        self.comp_score = 0
        self.rounds = 0
        self.you_var.set("You chose: —")
        self.comp_var.set("Computer chose: —")
        self.result_var.set("")
        self.msg_var.set("Scores cleared. Make your move!")
        self.score_var.set("You 0 : 0 Computer")


if __name__ == "__main__":
    root = tk.Tk()
    app = SPSApp(root)
    root.mainloop()
