import json, os

FILENAME = "contacts.json"


def load_contacts():
    if os.path.exists(FILENAME):
        with open(FILENAME) as f:
            return json.load(f)
    return {}


def save_contacts(contacts):
    with open(FILENAME, "w") as f:
        json.dump(contacts, f, indent=2)


def add_contact(contacts, name, phone, email=""):
    key = name.lower().strip()
    contacts[key] = {"name": name, "phone": phone, "email": email}
    save_contacts(contacts)
    print(f"✅ Contact '{name}' saved.")


def search_contact(contacts, query):
    query = query.lower()
    results = [
        c
        for c in contacts.values()
        if query in c["name"].lower()
        or query in c["phone"]
        or query in c.get("email", "").lower()
    ]
    return results


def display_contacts(contacts):
    if not contacts:
        print("📭 No contacts found.")
        return
    print(f"{'─'*45}")
    for c in contacts.values():
        print(f"  👤 {c['name']}")
        print(f"     📞 {c['phone']}")
        if c.get("email"):
            print(f"     📧 {c['email']}")
        print(f"{'─'*45}")


# ── Demo ──
book = load_contacts()
add_contact(book, "Emeka Okafor", "+2348012345678", "emeka@winet.ng")
add_contact(book, "Fatima Bello", "+2349023456789")
add_contact(book, "Tunde Adeyemi", "+2348034567890", "tunde@email.com")

display_contacts(book)
results = search_contact(book, "fatima")
print(f"Search 'fatima': {len(results)} result(s)")
print(f"Found: {results[0]['name']} — {results[0]['phone']}")
