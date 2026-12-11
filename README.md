
# Logic-Based Home Security System

## Project Overview
This project implements a rule-based home security system using propositional logic and forward chaining in Python.

## Objective
To detect suspicious activities, intrusion attempts, and fire emergencies using sensor facts and logical rules.

## Technologies Used
- Python
- Visual Studio Code
- Propositional Logic
- Forward Chaining

## Features
- Motion detection
- Door and window monitoring
- Smoke detection
- Temperature monitoring
- Intrusion detection
- Fire detection
- Automatic alarm triggering
- Notification system

## Knowledge Base
The system uses logical facts and 15 rules to infer security events.

## Test Scenarios
1. All Clear
2. Intrusion Attempt
3. Fire Detection
4. False Positive

## Algorithm
1. Accept initial sensor facts.
2. Store facts in the knowledge base.
3. Check all logical rules.
4. Apply rules when conditions are satisfied.
5. Add newly inferred facts.
6. Repeat until no new facts are generated.
7. Display the final security decision.

## How to Run

```bash
python main.py
```

## Conclusion
The project demonstrates how propositional logic and forward chaining can be used to create an intelligent home security system that automatically detects potential threats and generates appropriate alerts.
