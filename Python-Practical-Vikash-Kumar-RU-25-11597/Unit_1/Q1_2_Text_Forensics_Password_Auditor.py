# Name: Vikash Kumar
# Roll Number / ERP: RU-25-11597
# Unit: 1
# Question Number: 1.2


import re
from collections import Counter

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
reversed_words = [w[::-1] for w in words]

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper, "| Lowercase:", lower, "| Digits:", digits)
print("Special symbols:", special, "| Spaces:", spaces)
print("Palindrome words:", palindrome_words or "None")
print("Reversed words:", reversed_words)

# Mask an email address or phone number if present.
masked = paragraph
masked = re.sub(r'([\w.-])[A-Za-z0-9._%+-]*(@[\w.-]+\.[A-Za-z]{2,})',
                r'\1***\2', masked)
masked = re.sub(r'\b(\d{2})\d{6,}(\d{2})\b', r'\1******\2', masked)
print("Masked preview:", masked[:120] + ("..." if len(masked) > 120 else ""))

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]
labels = ["Length >= 10", "Mixed uppercase/lowercase", "Contains digit",
          "Contains symbol", "No spaces"]
print("\n--- PASSWORD AUDIT ---")
for label, passed in zip(labels, rules):
    print(f"{label}: {'PASS' if passed else 'FAIL'}")
score = sum(rules)
print(f"Password strength: {score}/5")
