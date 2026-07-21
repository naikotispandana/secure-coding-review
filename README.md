# 🔐 Secure Coding Review Tool

## 📌 Project Overview

The **Secure Coding Review Tool** is a Python-based static code analysis application developed to identify common security vulnerabilities in Python source code. Instead of executing the code, the tool scans the source file, detects insecure coding practices, classifies their severity, calculates a security score, and generates a professional PDF security report.

This project was developed as part of a **Cyber Security Internship** to demonstrate secure software development and code analysis skills.

---

## 🚀 Features

- Scan Python (.py) source files
- Detect common security vulnerabilities
- Classify issues as High, Medium, or Low severity
- Display vulnerability details with recommendations
- Calculate an overall security score
- Generate a PDF security report automatically
- Easy-to-use command-line interface

---

## 🛡️ Vulnerabilities Detected

- Hardcoded Passwords
- Hardcoded API Keys
- Use of `eval()`
- Use of `exec()`
- Shell Command Execution (`os.system()`)
- Insecure Pickle Deserialization
- Weak Random Number Generation (`random` module)

---

## 🛠️ Technologies Used

- Python 3
- ReportLab
- Regular Expressions (`re`)
- File Handling (`os`)

---

## 📂 Project Structure

```
Secure_Coding_Review/
│── secure_review.py
│── sample_vulnerable.py
│── requirements.txt
│── README.md
└── security_report.pdf (Generated Automatically)

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the project

```bash
python secure_review.py
```

### 4. Enter the Python file name

Example:

```
sample_vulnerable.py
```

The tool will scan the file, display the results in the terminal, and automatically generate **security_report.pdf**.

---

## 📊 Sample Output

```
Professional Secure Coding Review Tool

Scanning sample_vulnerable.py...

Security Issues Found

Line 12
Issue: Hardcoded Password
Severity: HIGH

Line 18
Issue: Use of eval()
Severity: HIGH

Scan Summary

Total Issues : 6
High : 4
Medium : 2
Low : 0

Security Score : 25/100
```

---

## 📄 Generated Report

After the scan completes, the tool automatically creates:

```
security_report.pdf
```

The report includes:

- Scanned File Name
- Detected Vulnerabilities
- Severity Levels
- Security Recommendations
- Overall Security Score

---

## 🎯 Learning Outcomes

Through this project, the following concepts were applied:

- Static Code Analysis
- Secure Coding Practices
- Python File Handling
- Regular Expressions
- Cybersecurity Fundamentals
- PDF Report Generation
