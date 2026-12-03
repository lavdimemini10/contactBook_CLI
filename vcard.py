"""Importi dhe eksporti i fushave baze te formatit vCard."""

from pathlib import Path

from contact import Contact


def export_vcard(contacts, path):
    """Shkruan emrin, telefonin, email-in dhe etiketen e secilit kontakt."""
    lines = []
    for contact in contacts:
        # Çdo kontakt shkruhet si një kartelë më vete sipas strukturës vCard.
        lines.append("BEGIN:VCARD")
        lines.append("VERSION:3.0")
        lines.append(f"FN:{contact.name}")
        if contact.phone:
            lines.append(f"TEL:{contact.phone}")
        if contact.email:
            lines.append(f"EMAIL:{contact.email}")
        if contact.tag:
            lines.append(f"CATEGORIES:{contact.tag}")
        lines.append("END:VCARD")

    # vCard përdor fund rreshti CRLF; skedari ruhet me kodim UTF-8.
    text = "\r\n".join(lines)
    if lines:
        text += "\r\n"
    Path(path).write_text(text, encoding="utf-8")


def import_vcard(path):
    """Lexon vCard te thjeshta dhe kthen nje liste objektesh Contact."""
    text = Path(path).read_text(encoding="utf-8")
    contacts = []
    card = {}

    # Normalizon fundet e rreshtave dhe shton shenjën përfundimtare
    # që edhe kartela e fundit të përpunohet nëse skedari s'e ka atë.
    for line in text.replace("\r\n", "\n").splitlines() + ["END:VCARD"]:
        line = line.strip()
        if line.upper() == "BEGIN:VCARD":
            card = {}
        elif line.upper() == "END:VCARD":
            # Emri i plotë (FN) kërkohet për të krijuar një kontakt.
            if card.get("FN"):
                try:
                    contact = Contact(
                        card["FN"], card.get("TEL", ""),
                        card.get("EMAIL", ""), card.get("CATEGORIES", "")
                    )
                    contacts.append(contact)
                except ValueError as error:
                    print(f"U anashkalua nje karte: {error}")
            card = {}
        elif ":" in line:
            key, value = line.split(":", 1)
            # Heqim parametrat opsionale, p.sh. TEL;TYPE=CELL.
            property_name = key.split(";")[0].upper()
            # Ruajmë fushën me emrin bazë dhe injorojmë parametrat opsionalë.
            card[property_name] = value

    return contacts
