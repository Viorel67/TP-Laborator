import argparse
import hashlib
import os

MAGIC = {
    bytes.fromhex("89504e47"): "PNG",
    b"%PDF": "PDF",
    bytes.fromhex("504b0304"): "ZIP",
    b"GIF8": "GIF",
}


def tip(head):
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    return "necunoscut"


def amprenta_fisier(cale):
    with open(cale, "rb") as f:
        date = f.read()
    return {
        "nume": os.path.basename(cale),
        "tip": tip(date[:8]),
        "sha256": hashlib.sha256(date).hexdigest()[:16],
    }


def scaneaza(folder):
    rezultat = []
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            rezultat.append(amprenta_fisier(cale))
    return rezultat


def main():
    parser = argparse.ArgumentParser(description="Amprenteaza fisierele dintr-un director.")
    parser.add_argument("folder")
    args = parser.parse_args()
    for fisa in scaneaza(args.folder):
        print(f"{fisa['nume']:16} {fisa['tip']:14} {fisa['sha256']}")


if __name__ == "__main__":
    main()
