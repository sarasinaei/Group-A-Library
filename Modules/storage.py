#
import sys
from pathlib import Path
import json
from .models import Book, Magazine, Member, Loan

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

def _load_json(filename, default):
    path = DATA_DIR / filename
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except json.JSONDecodeError:
        print(f"Error reading {filename}. File might be corrupted.")
        return default

def _save_json(filename, data):
    path = DATA_DIR / filename
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def load_items():
    raw_data = _load_json("items.json", [])
    items = []
    for item_dict in raw_data:
        if "isbn" in item_dict:
            items.append(Book.from_dict(item_dict))
        elif "issue" in item_dict:
            items.append(Magazine.from_dict(item_dict))
    return items

def save_items(items):
    raw_data = [item.to_dict() for item in items]
    _save_json("items.json", raw_data)

def load_members():
    raw_data = _load_json("members.json", [])
    return [Member(**m) for m in raw_data]

def save_members(members):
    raw_data = [m.to_dict() for m in members]
    _save_json("members.json", raw_data)

def load_loans():
    raw_data = _load_json("loans.json", [])
    return [Loan(**l) for l in raw_data]

def save_loans(loans):
    raw_data = [l.to_dict() for l in loans]
    _save_json("loans.json", raw_data)
