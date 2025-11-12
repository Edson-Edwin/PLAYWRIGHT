🧠 About the Project

This repository contains end-to-end automated UI tests for the SauceDemo
 website using Playwright with Python and Pytest.

The project is designed for students and beginners who want to learn:

How to automate web browsers with Playwright.

How to write structured test cases using Pytest.

How to validate web elements, URLs, and form submissions.

How to debug failures using Playwright Inspector and screenshots.

🧰 Tech Stack
Tool	Purpose
🐍 Python 3.13+	Programming language
🧪 Pytest	Testing framework
🎭 Playwright	Web automation & browser control
🌐 SauceDemo	Demo e-commerce site for testing
💻 PowerShell / PyCharm	Environment for running tests
🚀 Features Covered

✅ Login automation with test credentials

🛒 Add to cart & remove items

💳 Complete checkout process

⚠️ Intentional failing test examples (for students to learn debugging)

📸 Screenshot and HTML capture on failures

🔍 Uses Playwright’s sync API with automatic waits

🧪 How to Run Tests
1️⃣ Clone the repository
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>

2️⃣ Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1    # (Windows)

3️⃣ Install dependencies
pip install pytest pytest-playwright
python -m playwright install

4️⃣ Run tests

To see the browser actions:

pytest --headed -vv


Run a specific test:

pytest tests/test_saucedemo_checkout.py::test_add_multiple_items_and_checkout --headed

🧩 Educational Example

This repo also includes a demo fail test file that intentionally triggers small errors — such as wrong locators, URL mismatches, and forced assertions — to help students understand how Playwright reports failures.

🖼️ Example Output
Login successful.
E   playwright._impl._errors.TimeoutError: Timeout 5000ms exceeded waiting for selector "button:has-text('Add to carts')"


➡️ Students can see the exact cause and line of failure — a great way to understand Playwright’s debugging power.

📂 Project Structure
📦 playwright-testing-demo
├── tests/
│   ├── test_saucedemo_checkout.py     # Full working tests
│   ├── demo_fail_test.py              # Intentional failing examples
├── debug_outputs/                     # Screenshots & HTML saved on failure
├── .venv/                             # Virtual environment
├── README.md                          # Project documentation
└── requirements.txt                   # Dependencies

🧑‍🏫 Perfect For

Students learning software testing automation

Teachers demonstrating real-world testing tools

Beginners practicing Pytest & Playwright

Anyone exploring browser automation concepts

⭐ If you find this useful

Please ⭐ star the repository and share it with other learners!
