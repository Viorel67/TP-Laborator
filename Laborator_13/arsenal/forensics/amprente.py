import argparse
import hashlib
import os

MAGIC = {
    b"\\x89PNG": "PNG",
    b"%PDF": "PDF",
    b"PK\\x03\\x04": "ZIP",
}


def tip(head):
    """Identifica tipul fisierului dupa semnatura (magic bytes)."""
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    return "necunoscut"


def amprenta_fisier(cale):
    """Citeste un fisier binar si intoarce numele, tipul si SHA-256."""
    with open(cale, "rb") as f:
        date = f.read()

    return {
        "nume": os.path.basename(cale),
        "tip": tip(date[:8]),
        "sha256": hashlib.sha256(date).hexdigest()[:16],
    }


def scaneaza(folder):
    """Scaneaza fisierele dintr-un director, in ordine alfabetica."""
    rez = []
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            rez.append(amprenta_fisier(cale))
    return rez


def main():
    parser = argparse.ArgumentParser(
        description="Identifica tipul fisierelor si calculeaza amprenta SHA-256."
    )
    parser.add_argument("folder", help="Directorul care contine fisierele de scanat")
    args = parser.parse_args()

    for fisa in scaneaza(args.folder):
        print(f"{fisa['nume']:14} {fisa['tip']:11} {fisa['sha256']}")


if __name__ == "__main__":
    main()
