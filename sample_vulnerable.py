"""
sample_vulnerable.py

WARNING:
This file is intentionally insecure and should only be used
for testing the Secure Coding Review Tool.
"""

import os
import random
import pickle

# Hardcoded credentials (Insecure)
username = "admin"
password = "admin123"

# Hardcoded API Key (Insecure)
api_key = "ABC123XYZ789"

# User input
user_input = input("Enter a command: ")

# Insecure use of eval()
result = eval(user_input)

# Insecure shell command execution
os.system("dir")

# Weak random number generator
otp = random.randint(1000, 9999)
print("Generated OTP:", otp)

# Insecure pickle deserialization
data = b"sample_data"
pickle.loads(data)

print("Program Finished")