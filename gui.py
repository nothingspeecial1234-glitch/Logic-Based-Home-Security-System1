
import tkinter as tk
from tkinter import ttk
from main import HomeSecuritySystem


class SecurityDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Home Security System")
        self.root.geometry("950x650")
        self.root.configure(bg="#101827")
        self.root.resizable(False, False)

        self.security = HomeSecuritySystem()

        self.scenarios = {
            "All Clear": {"day", "home_mode"},
            "Intrusion Attempt": {
                "motion", "night", "door_open", "away_mode"
            },
            "Fire Detection": {
                "smoke_detected", "high_temperature"
            },
            "False Positive": {
                "motion", "day", "home_mode"
            }
        }

        self.create_dashboard()

    def create_dashboard(self):
        title = tk.Label(
            self.root,
            text="HOME SECURITY SYSTEM",
            font=("Arial", 25, "bold"),
            bg="#101827",
            fg="white"
        )
        title.pack(pady=20)

        subtitle = tk.Label(
            self.root,
            text="Logic-Based Smart Home Monitoring Dashboard",
            font=("Arial", 12),
            bg="#101827",
            fg="#9ca3af"
        )
        subtitle.pack()

        self.status_card = tk.Frame(
            self.root,
            bg="#1e293b",
            padx=30,
            pady=20
        )
        self.status_card.pack(pady=25, padx=40, fill="x")

        tk.Label(
            self.status_card,
            text="SYSTEM STATUS",
            font=("Arial", 12, "bold"),
            bg="#1e293b",
            fg="white"
        ).pack()

        self.status_label = tk.Label(
            self.status_card,
            text="SYSTEM READY",
            font=("Arial", 23, "bold"),
            bg="#1e293b",
            fg="#22c55e"
        )
        self.status_label.pack(pady=10)

        tk.Label(
            self.root,
            text="SELECT TEST SCENARIO",
            font=("Arial", 14, "bold"),
            bg="#101827",
            fg="white"
        ).pack(pady=10)

        button_frame = tk.Frame(self.root, bg="#101827")
        button_frame.pack(pady=10)

        for scenario in self.scenarios:
            button = tk.Button(
                button_frame,
                text=scenario,
                font=("Arial", 11, "bold"),
                bg="#2563eb",
                fg="white",
                activebackground="#1d4ed8",
                width=20,
                pady=12,
                command=lambda s=scenario: self.run_scenario(s)
            )
            button.pack(pady=7)

        self.output = tk.Text(
            self.root,
            height=12,
            width=95,
            bg="#1e293b",
            fg="#e5e7eb",
            font=("Consolas", 10),
            relief="flat",
            padx=12,
            pady=10
        )
        self.output.pack(pady=20, padx=30)

        self.output.insert(
            tk.END,
            "Welcome to Home Security System!\n"
            "Select a scenario to start monitoring.\n"
        )
        self.output.config(state="disabled")

    def run_scenario(self, scenario_name):
        facts = self.scenarios[scenario_name]

        self.security.facts = set(facts)
        inferred = set(facts)

        logs = []
        logs.append(f"SCENARIO: {scenario_name}")
        logs.append("-" * 45)
        logs.append("Initial Sensor Facts:")

        for fact in sorted(facts):
            logs.append(f"  {fact}")

        logs.append("\nForward Chaining Inference:")

        changed = True

        while changed:
            changed = False

            for conditions, conclusion in self.security.rules:
                if conditions.issubset(inferred):
                    if conclusion not in inferred:
                        inferred.add(conclusion)
                        logs.append(
                            f"Rule Applied: {conditions} -> {conclusion}"
                        )
                        changed = True

        self.security.facts = inferred

        logs.append("\nFinal Decision:")

        if "alarm_triggered" in inferred:
            self.status_label.config(
                text="ALARM TRIGGERED!",
                fg="#ef4444"
            )
            logs.append("ALARM TRIGGERED!")
        else:
            self.status_label.config(
                text="HOME IS SAFE",
                fg="#22c55e"
            )
            logs.append("No Alarm. Home is Safe.")

        if "notification_sent" in inferred:
            logs.append("Notification Sent!")

        logs.append("\nAll Inferred Facts:")

        for fact in sorted(inferred):
            logs.append(f"  {fact}")

        self.output.config(state="normal")
        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, "\n".join(logs))
        self.output.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = SecurityDashboard(root)
    root.mainloop()
