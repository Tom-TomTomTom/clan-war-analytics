"""Prompt for the developer portal password and store it in .env."""
import getpass
import os
import re

ENV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")

password = getpass.getpass("Developer portal password (input is hidden): ")
if not password:
    raise SystemExit("No password entered, .env left unchanged.")

value = "'" + password.replace("\\", "\\\\").replace("'", "\\'") + "'"
line = f"COC_PASSWORD={value}"

with open(ENV_PATH, encoding="utf-8") as f:
    content = f.read()

if re.search(r"^COC_PASSWORD=.*$", content, flags=re.M):
    content = re.sub(r"^COC_PASSWORD=.*$", lambda _: line, content, flags=re.M)
else:
    content = content.rstrip("\n") + "\n" + line + "\n"

with open(ENV_PATH, "w", encoding="utf-8") as f:
    f.write(content)
os.chmod(ENV_PATH, 0o600)

print("Saved to .env")
