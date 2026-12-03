"""Leximi dhe shkrimi i kontakteve ne JSON."""

import json
from pathlib import Path

from contact import Contact


DATA_FILE = Path(__file__).with_name("contacts.json")


def load_contacts():
    """Lexon kontaktet dhe krijon objektet Contact."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            saved_contacts = json.load(file)
        return [Contact(**row) for row in saved_contacts]
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        print(f"Nuk mund t'i lexoj kontaktet: {error}")
        return []


def save_contacts(contacts):
    """Kthen kontaktet ne fjalore dhe i ruan ne JSON."""
    rows = [contact.to_dict() for contact in contacts]
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(rows, file, indent=2, ensure_ascii=False)
