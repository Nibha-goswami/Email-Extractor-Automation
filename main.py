import re
import os

file_path = os.path.join(os.path.dirname(__file__), "data.txt")
output_path = os.path.join(os.path.dirname(__file__), "emails.txt")

with open(file_path, "r") as file:
    text = file.read()

emails = re.findall(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    text
)

print("Email Addresses Found:")
if not emails:
    print("No email addresses found!")

for email in emails:
    print(email)

print("\nTotal Emails Found:", len(emails))

with open(output_path, "w") as file:
    for email in emails:
        file.write(email + "\n")

print("\nEmails saved successfully in emails.txt")