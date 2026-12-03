"""Klasa Contact perfaqeson nje person ne librin e kontakteve."""


class Contact:
    def __init__(self, name, phone="", email="", tag=""):
        # Heq hapësirat e tepërta në skajet e vlerave.
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()
        self.tag = tag.strip()

        # Emri është fusha e vetme e detyrueshme për një kontakt.
        if not self.name:
            raise ValueError("Emri nuk mund te jete bosh.")
        # Lejohen shifrat, hapësirat dhe shenja + në numrin e telefonit.
        if self.phone and not self.phone.replace(" ", "").replace("+", "").isdigit():
            raise ValueError("Telefoni mund te kete shifra, hapesira dhe +.")
        # Kontroll i thjeshtë i formatit; nuk verifikon nëse adresa ekziston.
        if self.email and ("@" not in self.email or "." not in self.email):
            raise ValueError("Adresa e email-it nuk duket e vlefshme.")

    def to_dict(self):
        """Kthen objektin ne fjalor, qe te mund te ruhet ne JSON."""
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "tag": self.tag,
        }

    def __str__(self):
        # Krijon një rresht të lexueshëm për paraqitjen në terminal.
        return (f"{self.name} | Tel: {self.phone or '-'} | "
                f"Email: {self.email or '-'} | Etiketa: {self.tag or '-'}")
