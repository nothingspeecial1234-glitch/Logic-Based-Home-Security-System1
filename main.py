
class HomeSecuritySystem:
    def __init__(self):
        self.facts = set()

        # Knowledge Base: Logical Rules
        self.rules = [
            ({"motion", "night"}, "suspicious_activity"),
            ({"door_open", "away_mode"}, "unauthorized_entry"),
            ({"window_open", "away_mode"}, "unauthorized_entry"),
            ({"unauthorized_entry"}, "intrusion_detected"),
            ({"smoke_detected"}, "fire_detected"),
            ({"fire_detected"}, "alarm_triggered"),
            ({"intrusion_detected"}, "alarm_triggered"),
            ({"suspicious_activity"}, "notification_sent"),
            ({"motion", "day"}, "normal_activity"),
            ({"door_open", "home_mode"}, "normal_activity"),
            ({"window_open", "home_mode"}, "normal_activity"),
            ({"high_temperature", "smoke_detected"}, "fire_emergency"),
            ({"fire_emergency"}, "alarm_triggered"),
            ({"intrusion_detected"}, "notification_sent"),
            ({"fire_detected"}, "notification_sent")
        ]

    def forward_chaining(self, initial_facts):
        self.facts = set(initial_facts)

        print("\nInitial Facts:")
        for fact in sorted(self.facts):
            print(" -", fact)

        print("\nInference Process:")

        new_fact_found = True

        while new_fact_found:
            new_fact_found = False

            for conditions, conclusion in self.rules:
                if conditions.issubset(self.facts):
                    if conclusion not in self.facts:
                        self.facts.add(conclusion)
                        print(
                            f"Rule Applied: {conditions} -> {conclusion}"
                        )
                        new_fact_found = True

        print("\nFinal Inferred Facts:")
        for fact in sorted(self.facts):
            print(" -", fact)

        print("\nFinal Decision:")

        if "alarm_triggered" in self.facts:
            print("🚨 ALARM TRIGGERED!")
        else:
            print("✅ No Alarm. Home is Safe.")

        if "notification_sent" in self.facts:
            print("📱 Notification Sent!")

    def run_scenario(self, scenario_name, initial_facts):
        print("\n" + "=" * 50)
        print("SCENARIO:", scenario_name)
        print("=" * 50)

        self.forward_chaining(initial_facts)


def main():
    security = HomeSecuritySystem()

    scenarios = {
        "1. All Clear": {
            "day",
            "home_mode"
        },

        "2. Intrusion Attempt": {
            "motion",
            "night",
            "door_open",
            "away_mode"
        },

        "3. Fire Detection": {
            "smoke_detected",
            "high_temperature"
        },

        "4. False Positive": {
            "motion",
            "day",
            "home_mode"
        }
    }

    for scenario_name, facts in scenarios.items():
        security.run_scenario(scenario_name, facts)


if __name__ == "__main__":
    main()
