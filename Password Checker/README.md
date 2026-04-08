🔐 CLI Password Strength Checker

A modular command-line password strength checker built in Python.
It evaluates passwords using validation rules, scoring algorithms, and feedback to help users create stronger and more secure passwords.

🚀 Features
Password validation (length, uppercase, lowercase, digits, symbols)
Strength scoring system (0–100)
Feedback and improvement suggestions
Command-line interface
Modular architecture (validator, scorer, feedback, CLI)
🛠️ How It Works

The application follows a three-step process:

Validation

Checks if the password meets required rules:

Minimum length
Character requirements (uppercase, lowercase, digits, symbols)
No spaces
Scoring

Calculates a score based on:

Length (30 points)
Character variety (40 points)
Uniqueness (30 points)
Feedback

Provides suggestions based on:

Missing requirements
Weak patterns (e.g., "123", "abc", "qwerty")
Low scoring areas
▶️ Usage
python cli.py check "YourPassword123!"

Example output:

Score: 82/100
Strength: Strong
Suggestions: Add more unique characters for maximum strength.
📦 Installation
git clone https://github.com/your-username/password-checker.git
cd password-checker
python cli.py
📁 Project Structure
password-checker/
├── cli.py
├── validator.py
├── scorer.py
├── feedback.py
└── README.md
🤝 Contributing
Fork the repository
Create a new branch
Commit changes
Push to the branch
Open a pull request

👤 Author
BRIAN EKAI