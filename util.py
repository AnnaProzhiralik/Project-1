import os
import re
ENTRIES_DIR = "entries"
def list_entries():
    """Повертає список усіх статей"""
    files = os.listdir(ENTRIES_DIR)
    return sorted([re.sub(r"\.md$", "", f) for f in files if f.endswith(".md")])
def get_entry(title):
    """Повертає вміст статті або None"""
    try:
        with open(f"{ENTRIES_DIR}/{title}.md", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None

def save_entry(title, content):
    """Зберігає статтю"""
    with open(f"{ENTRIES_DIR}/{title}.md", "w", encoding="utf-8") as f:
        f.write(content)