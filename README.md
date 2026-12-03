# Menaxheri i thjeshte i kontakteve

Ky variant eshte ne dosje te ndare nga projekti fillestar. Ai zbaton CRUD, kerkim sipas emrit/telefonit/email-it, etiketa dhe import/eksport te fushave baze vCard.

## Ndezja

Hap terminalin ne kete dosje dhe ekzekuto:

```text
python main.py
```

Te dhenat ruhen ne `contacts.json` brenda kesaj dosjeje, vecmas nga skedaret e projektit fillestar.

## Skedaret

- `main.py`: menuja dhe veprimet e perdoruesit.
- `contact.py`: klasa Contact dhe paraqitja e nje kontakti.
- `storage.py`: leximi dhe shkrimi i JSON.
- `vcard.py`: importi dhe eksporti i emrit, telefonit, email-it dhe etiketes ne vCard 3.0.

## Konceptet per prezantim

- Klasa `Contact` krijon objekte per kontaktet.
- Lista `contacts` mban objektet gjate perdorimit te programit.
- Funksionet ndajne punet e menusë ne hapa te vegjel.
- Kushtet dhe cikli `while` zgjedhin dhe perserisin veprimet.
- `json.dump()` shkruan te dhenat, ndersa `json.load()` i lexon.
- CRUD do te thote krijim, lexim, perditesim dhe fshirje.

Per ta mbajtur shembullin te lehte, ruhen nje telefon dhe nje email per kontakt. vCard-i mbulon fushat baze te listuara me siper.
