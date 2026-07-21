import re
import os

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

# -------------------------------
# Secure Coding Review Tool
# -------------------------------

SECURITY_RULES = [
    {
        "name": "Use of eval()",
        "pattern": r"\beval\s*\(",
        "severity": "HIGH",
        "deduction": 20,
        "recommendation": "Avoid eval(). Use safer alternatives."
    },
    {
        "name": "Use of exec()",
        "pattern": r"\bexec\s*\(",
        "severity": "HIGH",
        "deduction": 20,
        "recommendation": "Avoid exec()."
    },
    {
        "name": "Hardcoded Password",
        "pattern": r'password\s*=\s*["\'].*["\']',
        "severity": "HIGH",
        "deduction": 15,
        "recommendation": "Store passwords in environment variables."
    },
    {
        "name": "Hardcoded API Key",
        "pattern": r'api_key\s*=\s*["\'].*["\']',
        "severity": "HIGH",
        "deduction": 15,
        "recommendation": "Never hardcode API keys."
    },
    {
        "name": "Pickle Usage",
        "pattern": r"pickle\.loads\s*\(",
        "severity": "MEDIUM",
        "deduction": 10,
        "recommendation": "Avoid untrusted pickle data."
    },
    {
        "name": "Weak Random Generator",
        "pattern": r"\brandom\.",
        "severity": "MEDIUM",
        "deduction": 5,
        "recommendation": "Use the secrets module for security."
    },
    {
        "name": "Shell Command Execution",
        "pattern": r"os\.system\s*\(",
        "severity": "HIGH",
        "deduction": 20,
        "recommendation": "Avoid os.system(). Use subprocess safely."
    }
]


def scan_file(filename):

    if not os.path.exists(filename):
        print("File not found.")
        return

    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()

    issues = []
    score = 100

    print("\n" + "=" * 60)
    print("SECURE CODING REVIEW")
    print("=" * 60)

    print(f"\nScanning File : {filename}\n")

    for line_number, line in enumerate(lines, start=1):

        for rule in SECURITY_RULES:

            if re.search(rule["pattern"], line):

                issues.append({
                    "line": line_number,
                    "issue": rule["name"],
                    "severity": rule["severity"],
                    "recommendation": rule["recommendation"]
                })

                score -= rule["deduction"]

    if score < 0:
        score = 0

    high = 0
    medium = 0
    low = 0

    if issues:

        print("Security Issues Found\n")

        for issue in issues:

            print("-" * 60)
            print(f"Line Number   : {issue['line']}")
            print(f"Issue         : {issue['issue']}")
            print(f"Severity      : {issue['severity']}")
            print(f"Recommendation: {issue['recommendation']}")

            if issue["severity"] == "HIGH":
                high += 1
            elif issue["severity"] == "MEDIUM":
                medium += 1
            else:
                low += 1

    else:

        print("No security issues found.")

    print("\n" + "=" * 60)
    print("SCAN SUMMARY")
    print("=" * 60)

    print(f"Total Issues : {len(issues)}")
    print(f"High         : {high}")
    print(f"Medium       : {medium}")
    print(f"Low          : {low}")

    print(f"\nSecurity Score : {score}/100")

    if score >= 90:
        print("Risk Level : LOW")
    elif score >= 70:
        print("Risk Level : MEDIUM")
    else:
        print("Risk Level : HIGH")
    generate_pdf_report(filename, issues, score)


def generate_pdf_report(filename, issues, score):

    pdf = SimpleDocTemplate("security_report.pdf")
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("Secure Coding Review Report", styles["Title"]))
    content.append(Paragraph(f"Scanned File: {filename}", styles["Normal"]))
    content.append(Paragraph(f"Security Score: {score}/100", styles["Normal"]))
    content.append(Paragraph("<br/>", styles["Normal"]))

    if len(issues) == 0:
        content.append(Paragraph("No security issues found.", styles["Normal"]))
    else:
        for issue in issues:
            content.append(
                Paragraph(
                    f"<b>Line {issue['line']}</b><br/>"
                    f"Issue: {issue['issue']}<br/>"
                    f"Severity: {issue['severity']}<br/>"
                    f"Recommendation: {issue['recommendation']}<br/><br/>",
                    styles["Normal"]
                )
            )

    pdf.build(content)

    print("\nPDF Report Generated Successfully!")
    print("File saved as: security_report.pdf")


if __name__ == "__main__":

    print("=" * 60)
    print("Professional Secure Coding Review Tool")
    print("=" * 60)

    filename = input("\nEnter Python file name: ")

    scan_file(filename)