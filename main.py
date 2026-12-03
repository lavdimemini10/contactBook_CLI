"""Menuja e menaxherit te thjeshte te kontakteve."""

from contact import Contact
from storage import load_contacts, save_contacts
from vcard import export_vcard, import_vcard


# Paraqet kontaktet me numra që përdoruesi t'i zgjedhë më lehtë.
def show_contacts(contacts):
    if not contacts:
        print("Nuk ka kontakte.")
        return
    for number, contact in enumerate(contacts, start=1):
        print(f"{number}. {contact}")


def choose_contact(contacts):
    # Kthen objektin e zgjedhur; None përdoret kur lista ose zgjedhja është e pavlefshme.
    show_contacts(contacts)
    if not contacts:
        return None
    try:
        number = int(input("Numri i kontaktit: "))
        if 1 <= number <= len(contacts):
            return contacts[number - 1]
    except ValueError:
        pass
    print("Shkruaj nje numer qe gjendet ne liste.")
    return None


def add_contact(contacts):
    # Krijimi i objektit kontrollon automatikisht vlefshmërinë e fushave.
    contact = Contact(
        input("Emri: "),
        input("Telefoni (opsional): "),
        input("Email-i (opsional): "),
        input("Etiketa (opsionale): "),
    )
    contacts.append(contact)
    save_contacts(contacts)
    print("Kontakti u shtua.")


def edit_contact(contacts):
    contact = choose_contact(contacts)
    if contact is None:
        return

    # Vlera ekzistuese ruhet kur përdoruesi shtyp Enter pa shkruar tekst të ri.
    print("Shtyp Enter per te lene fushen sic eshte.")
    name = input(f"Emri [{contact.name}]: ").strip() or contact.name
    phone = input(f"Telefoni [{contact.phone}]: ").strip() or contact.phone
    email = input(f"Email-i [{contact.email}]: ").strip() or contact.email
    tag = input(f"Etiketa [{contact.tag}]: ").strip() or contact.tag
    updated = Contact(name, phone, email, tag)
    contacts[contacts.index(contact)] = updated
    save_contacts(contacts)
    print("Kontakti u perditesua.")


def delete_contact(contacts):
    contact = choose_contact(contacts)
    if contact is not None:
        contacts.remove(contact)
        save_contacts(contacts)
        print("Kontakti u fshi.")


def search_contacts(contacts):
    # Përkthen emrat e fushave në atributet përkatëse të klasës Contact.
    field = input("Kerko sipas (emer/telefon/email): ").strip().lower()
    fields = {"emer": "name", "telefon": "phone", "email": "email"}
    if field not in fields:
        print("Zgjidh emer, telefon ose email.")
        return

    word = input("Teksti per kerkim: ").strip().lower()
    attribute = fields[field]
    # Kërkimi pranon edhe pjesë të emrit, telefonit ose email-it.
    matches = [contact for contact in contacts
               if word in getattr(contact, attribute).lower()]
    show_contacts(matches)


def change_tag(contacts):
    contact = choose_contact(contacts)
    if contact is not None:
        contact.tag = input("Etiketa e re: ").strip()
        save_contacts(contacts)
        print("Etiketa u ruajt.")


def main():
    # Ngarkon të dhënat një herë dhe i mban në memorie gjatë përdorimit.
    contacts = load_contacts()
    # Menuja përsëritet derisa përdoruesi të zgjedhë daljen.
    while True:
        print("\n--- Libri i Kontakteve ---")
        print("1. Shto kontakt     2. Shfaq kontaktet")
        print("3. Perditeso kontakt 4. Fshi kontakt")
        print("5. Kerko kontakt    6. Ndrysho etiketen")
        print("7. Eksporto vCard   8. Importo vCard")
        print("9. Dil")
        choice = input("Zgjedhja: ").strip()

        # Gabimet e të dhënave ose skedarëve shfaqen pa ndërprerë menynë.
        try:
            if choice == "1":
                add_contact(contacts)
            elif choice == "2":
                show_contacts(contacts)
            elif choice == "3":
                edit_contact(contacts)
            elif choice == "4":
                delete_contact(contacts)
            elif choice == "5":
                search_contacts(contacts)
            elif choice == "6":
                change_tag(contacts)
            elif choice == "7":
                path = input("Skedari per eksport (p.sh. contacts.vcf): ").strip()
                export_vcard(contacts, path)
                print("Kontaktet u eksportuan.")
            elif choice == "8":
                path = input("Skedari vCard per import: ").strip()
                imported = import_vcard(path)
                # Shton kartelat e lexuara dhe ruan listën e përditësuar.
                contacts.extend(imported)
                save_contacts(contacts)
                print(f"U importuan {len(imported)} kontakte.")
            elif choice == "9":
                print("Mirupafshim!")
                break
            else:
                print("Zgjidh nje numer nga 1 deri ne 9.")
        except (ValueError, OSError) as error:
            print(f"Veprimi nuk u krye: {error}")


if __name__ == "__main__":
    main()
