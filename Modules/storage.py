import sys
from pathlib import Path
import json
from .models import Book, Magazine, Member, Loan

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
#DATA_DIR = Path(__file__).parent.parent / "data"

def load_json(filename, default):
    
    path = DATA_DIR / filename
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except json.JSONDecodeError:
        print(f"Error: {filename} is corrupted.")
        return default

def save_json(filename, data):
    DATA_DIR.mkdir(exist_ok=True)
    path = DATA_DIR / filename
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

#----------------------------------------------------------------

def save_items(items):
    items_data = []
    for item in items:
        d = item.to_dict()
        if "isbn" in d:
            d["type"] = "Book"
        else:
            d["type"] = "Magazine"
        items_data.append(d)

    save_json("items.json", items_data)

def load_items():
    items_data = load_json("items.json", [])
    items = []
    for d in items_data:
        item_type = d.pop("type", None) # Remove 'type' before passing to from_dict
        if item_type == "Book":
            items.append(Book.from_dict(d))
        elif item_type == "Magazine":
            items.append(Magazine.from_dict(d))
    return items

def save_members(members):
    save_json("members.json", [m.to_dict() for m in members])

def load_members():
    data = load_json("members.json", [])
    return [Member.from_dict(d) for d in data]

def save_loans(loans):
    save_json("loans.json", [l.to_dict() for l in loans])

def load_loans():
    data = load_json("loans.json", [])
    return [Loan.from_dict(d) for d in data]



