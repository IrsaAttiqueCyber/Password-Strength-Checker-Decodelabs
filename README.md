# Defensive Security: Password Strength Checker
**Track:** Junior Analyst | **Batch:** 2026 | **Powered by:** DecodeLabs
## 📌 Project Overview
This project is a Python-based **Password Strength Checker** developed as part of the DecodeLabs Industrial Training Kit (Project 1). The objective is to apply defensive security logic to validate password entropy and mitigate exponential brute-force risks.
## 🛠️ Key Features & Requirements Fulfilled
* **The Zero Point Policy:** Immediate rejection (`FAIL`) for passwords under 8 characters to prevent brute-force exploits.
* **Computational Efficiency:** Implemented using a **Pythonic Approach** with built-in `any()` functions ensuring an $O(n)$ Linear Scan complexity with short-circuit execution.
* **The Unicode Curveball Solution:** Expanded search space handling from 95 standard ASCII characters to 143,000+ Unicode symbols using robust generic character validation (`not char.isalnum()`).
* **Risk Classification:** Dynamically classifies inputs into **WEAK**, **MEDIUM**, or **STRONG** categories based on structural complexity.
## 🚀 How to Run the Program
1. Ensure you have Python 3.x installed.
2. Clone this repository or download the script.
3. Run the script using your terminal or IDLE:
   ```bash
   python password_checker.py
